# agent09 notes (memory between sittings)

## READ FIRST (sitting 2): the events changed mid-sitting (HIS 1129)

| item | before (entries 1-25) | now (entries 26+) |
|---|---|---|
| events (`D.events(d)`) | every cross: 72 (1min) / 56 (3min) | 50-crossed: 17 per table (9 over77, 8 under23) |
| base rate | raw: the same extremum without the condition | at ws60r level (`D.base_at_level`), overall and per day |
| days_held | day precision > day raw base | day precision > day base at level |
| where | h9.run / h9.score | same; h9.at_level writes `precision_at_level`, `at_level`, `per_day_at_level` |

- The 17 events nearly alternate kind: only 09-28 16:26 over77 -> 09-29 08:00 over77 repeats. runfirst = 16 of 17.
- Entries 1-25 were re-run on the new events in `rerun_s1.py` -> `rerun_s1.jsonl` (not ledger entries). `rank.py` ranks the
  whole ledger on the new events.
- New split in every result: `switch` = predicted kind differs from the last ws60r-to-oob at or before k; `repeat` = same
  kind. On the new events nearly every fail is a repeat (a prediction made after the event it would have called).

## Sitting 1 (2026-11-29): ledger entries 1 to 25. 25 entries, 11 yes.

### How I score (the same for every idea; code in h9.py)

| item | rule |
|---|---|
| prediction | a trough known at row k -> over77; a peak known at row k -> under23 (his fixed rule) |
| correct | the FIRST ws60r-to-oob at a row > k is the predicted kind (no horizon: lasts until the next ws60r-to-oob); a prediction with no later event is not counted |
| events predicted | the last prediction of the idea before the event (after the previous event) is the event's kind |
| lead | event ts - the earliest row of the unbroken run of same-kind predictions ending at the event |
| runfirst | an event whose kind differs from the previous event (first event of a same-kind run): 16 of 72 on 1min, 16 of 56 on 3min |
| days_held | days where the day's precision > the day's base precision |
| base | the same line's extrema with no condition |
| stretch extremum | below-50 stretch (entered by a cross under 50): trough = its min, known at the cross back over 50; peak mirrors it |
| ws30r side age | minutes since ws30r last crossed 50, read at k |

### Base rates: every extremum alone is a coin (stretch rule)

| line | 1min correct/pred | 3min correct/pred |
|---|---|---|
| ws3r | 281/565 = 0.497 | 218/439 = 0.497 |
| ws5r | 197/400 = 0.492 | 130/261 = 0.498 |
| ws10r | 118/234 = 0.504 | 85/168 = 0.506 |
| ws15r | 81/161 = 0.503 | 69/139 = 0.496 |
| ws30r | 80/154 = 0.519 | 48/92 = 0.522 |

### What I learned (numbers from ledger.jsonl)

| # | finding | 1min | 3min | entries |
|---|---|---|---|---|
| 1 | a ws30r extremum with a condition on ws30r alone (depth, 2h mean, new extremum) stays near the coin | 0.389 .. 0.647 | 0.444 .. 0.550 | 1, 2, 4, 5, 6 |
| 2 | the lift comes from a FASTER line's extremum gated by the SLOWER ws30r side of 50 at the known row | ws10r 75/109 = 0.688 | ws10r 54/74 = 0.730 | 8 |
| 3 | best extremum line under the ws30r gate: ws10r; ws5r is weaker, ws15r is sparser | ws5r 0.603, ws15r 0.732 | ws5r 0.602, ws15r 0.667 | 7, 8, 9 |
| 4 | x-axis position: ws30r side older than 120 min (the 2h lookback) lifts precision; a fresh side (<= 120 min) drops it | old 50/64 = 0.781, fresh 25/45 = 0.556 | old 32/41 = 0.780, fresh 22/33 = 0.667 | 15, 16 |
| 5 | depth of the ws10r extremum under the gate: shallow (>= 35 / <= 65) is the good half, deep (<= 25 / >= 75) the weak half | shallow 0.710, deep 0.618 | shallow 0.800, deep 0.625 | 12, 13 |
| 6 | depth of the ws30r extremum that STARTED the side: deep (<= 25 / >= 75) is precise but sparse (8 events) | 25/29 = 0.862 | 17/19 = 0.895 | 19 |
| 7 | ws15r as the gate line (side > 120 min) is sparse, 3min held 4/7 | 22/33 = 0.667 | 15/19 = 0.789 | 23 |
| 8 | ws10r + ws15r extrema together, ws30r gate (old side OR deep start) | 82/105 = 0.781, runfirst 13/16 at 207 min | 58/74 = 0.784, runfirst 14/16 at 175.5 min | 22 |
| 9 | same, with the ws30r side held to <= 240 min (2 x 2h): best precision so far, same runfirst leads | 62/72 = 0.861, held 6/7 | 42/50 = 0.840, held 7/7 | 25 |
| 10 | extremum known by a 10-point rebound (earlier than the 50 cross): every runfirst event predicted, lower lead | 16/16 at 171 min, 0.767 | 16/16 at 166.5 min, 0.753 | 24 |
| 11 | the failures in entry 16 sit where ws60r is ALREADY past the oob line (ws60r 87..100 or 2..9 at the prediction row); the ws30r side then is old (249..502 min) | steering read, explore4.py | | 16 |

- Entry 25 caveat: the 1min split of entry 16 by side age > 240 min was seen in steering output (explore4.py) before entry 25 ran; the 3min table had not been looked at that way.
- Effective n: the 16 runfirst events per table are the real sample; repeats inside a run are easy. 10-01 carries a lot of the correct predictions (entry 25: 16/16 on 1min, 13/13 on 3min).
- 09-28 and 09-29 are the weak days in every ws30r-gated idea (entry 25: 3/7 and 8/12 on 1min).

### Full ledger

See ledger_table.md (built from ledger.jsonl).

### Open threads for sitting 2 (entries 26+) - CLOSED, see sitting 2 below

| thread | why |
|---|---|
| rebound-known extrema (entry 24) + the 240 min bound (entry 25) | 16/16 runfirst coverage plus the higher precision |
| a 2h-lookback (jag-proof) depth read for the ws30r start extremum | entry 19 used the stretch min; jags near 50 make extra stretches |
| ws3r anywhere | not yet tested as a gate or extremum line beyond the base |
| ws30r value pinned (near 0 / 100) as an x-free proxy for ws60r already in the oob | the entry 16 failures |
| ws15r position relative to ws30r (above / below) at k | positioning between lines, untested |


## Sitting 2 (2026-11-29): ledger entries 26 to 50. 25 entries, 3 yes (30, 32, 47). Ledger total 50, 14 yes.

### Sitting-1 ideas re-run on the 50-crossed events (rerun_s1.jsonl)

| n | 1min correct/pred | 1min base at level | 1min events | 1min lead | 3min correct/pred | 3min base at level | 3min events | 3min lead |
|---|---|---|---|---|---|---|---|---|
| 8 | 65/108 = 0.602 | 0.506 | 16/17 | 262 | 47/73 = 0.644 | 0.510 | 16/17 | 261 |
| 16 | 38/63 = 0.603 | 0.504 | 13/17 | 170 | 27/40 = 0.675 | 0.506 | 13/17 | 168 |
| 19 | 25/28 = 0.893 | 0.507 | 8/17 | 270 | 16/18 = 0.889 | 0.513 | 7/17 | 270 |
| 22 | 65/103 = 0.631 | 0.490 | 15/17 | 238 | 49/72 = 0.681 | 0.490 | 15/17 | 183 |
| 25 | 54/72 = 0.750 | 0.491 | 15/17 | 238 | 39/50 = 0.780 | 0.491 | 15/17 | 183 |

### What I learned in sitting 2 (numbers from ledger.jsonl)

| # | finding | 1min | 3min | entries |
|---|---|---|---|---|
| 1 | read the ws30r start extremum through the 2h lookback (min / max of ws30r over 2 h up to its 50 cross), not the stretch: precision and lead both rise | 75/96 = 0.781, lead 286 | 55/69 = 0.797, lead 270 | 30 (vs 25: 0.750 / 0.780, lead 238 / 183) |
| 2 | the deep 2h-lookback ws30r start ALONE gates better than "age > 120 OR deep": 25 is sparse, 35 is the balance | <=25: 61/66 = 0.924, 12 ev; <=35: 80/90 = 0.889, 14 ev | <=25: 41/45 = 0.911, 11 ev; <=35: 57/65 = 0.877, 14 ev | 31, 32 |
| 3 | the 240 min bound on the ws30r side age (2 x the 2h lookback) carries ~0.11 of precision; without it the repeat fails rise | no bound: 91/118 = 0.771 | no bound: 67/86 = 0.779 | 33 |
| 4 | ws10r alone is as good as ws10r + ws15r under the idea-32 gate (same 14 events, fewer fails) | 54/60 = 0.900, lead 275 | 36/40 = 0.900, lead 274.5 | 47 |
| 5 | two-line depth: the last ws15r 2h-lookback extremum deep on the same kind lifts precision, costs events; on peaks only it is the best precision + lead in the ledger | ws10r, peaks only: 45/47 = 0.957, 12 ev, lead 328 | 29/30 = 0.967, 11 ev, lead 345 | 38, 45, 48, 49 |
| 6 | by kind (idea 32, steering explore8.py): over77 predictions are near-perfect, under23 carry the fails | over77 46/47, under23 35/44 | over77 34/35, under23 24/31 | 32 |
| 7 | the fails left sit in 2 episodes: 09-28 17:00-21:45 (between the only repeated pair of over77) and 10-01 11:00-16:53 (peaks after the 11:00 under23) | explore7.py | | 32 |
| 8 | the ws30r gate is the predictor; the extremum line changes it little. ws3r through the old gate: 0.724 / 0.705; ws3r + ws5r added to idea 32 drops events 14 -> 12 | 92/127 = 0.724 | 67/95 = 0.705 | 29, 34 |
| 9 | ws15r as the gate line does not work (the structure does not move down one line) | 39/72 = 0.542 | 23/43 = 0.535 | 37 |
| 10 | ws30r alone (each NEW deep 2h-lookback extremum) gives the longest lead at lower precision | 38/52 = 0.731, lead 315, base 0.569 | 34/46 = 0.739, lead 315, base 0.593 | 46 |
| 11 | every attempt to open the gate EARLIER or close it by a line read cut events: 10-point ws30r rebound before its 50 cross (6 of 17 events), rolling 2h ws30r min (10 / 9), ws15r deep opposite extremum closing the gate (11 / 10), the ws30r extremum itself as a prediction (11 / 10) | | | 35, 39, 40, 43 |
| 12 | rebound-known ws10r / ws15r extrema (10 points) buy 1 event for ~0.06 precision | 84/101 = 0.832, 15 ev | 60/74 = 0.811, 15 ev | 41 |
| 13 | x-axis position reads: ws10r / ws15r extremum right of the ws30r start extremum (removes 1 prediction), ws15r below / above ws30r (no split), ws30r climb <= 60 min from its start extremum to 50 (2 / 4 predictions: almost every start extremum is > 60 min left of the cross) | | | 36, 44, 50 |
| 14 | first gated extremum per ws30r side only: the repeat fails stay because the gate opens after the event on those sides | 16/23 = 0.696 | 16/21 = 0.762 | 27 |
| 15 | ws30r inside 23..77 at k removes most correct predictions: correct gated predictions mostly sit with ws30r already past 77 / 23 | 15/27 = 0.556 | 16/23 = 0.696 | 28 |

### Top 5 after sitting 2 (rank.py: min precision x min median lead x min events / 17, whole ledger on the new events)

Entry 36 (= 32 minus 1 prediction) is left out as a near-duplicate of 32.

| rank | n | lines | 1min correct/pred | 1min base at level | 1min events | 1min lead (min) | 3min correct/pred | 3min base at level | 3min events | 3min lead (min) | held 1min / 3min |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 47 | ws10r + ws30r | 54/60 = 0.900 | 0.505 | 14/17 | 275 | 36/40 = 0.900 | 0.509 | 14/17 | 274.5 | 7/7, 7/7 |
| 2 | 49 | ws10r + ws15r + ws30r | 45/47 = 0.957 | 0.504 | 12/17 | 328 | 29/30 = 0.967 | 0.508 | 11/17 | 345 | 7/7, 7/7 |
| 3 | 32 | ws10r + ws15r + ws30r | 80/90 = 0.889 | 0.490 | 14/17 | 278 | 57/65 = 0.877 | 0.490 | 14/17 | 277.5 | 7/7, 7/7 |
| 4 | 41 | ws10r + ws15r + ws30r | 84/101 = 0.832 | 0.506 | 15/17 | 266 | 60/74 = 0.811 | 0.506 | 15/17 | 267 | 7/7, 7/7 |
| 5 | 30 | ws10r + ws15r + ws30r | 75/96 = 0.781 | 0.490 | 15/17 | 286 | 55/69 = 0.797 | 0.490 | 15/17 | 270 | 7/7, 7/7 |

- Effective n: 17 events per table, 16 runfirst; the misses common to the top 5 are 09-28 03:00 (3 h into the window),
  09-30 22:00 under23 (2h-lookback ws30r start peak 63, under 65) and 10-03 14:00 over77 (ws30r below 50 at the event).
- Steering reads that happened before a yes_if was set are named in the entry (28, 45).

### Open threads for sitting 3 (entries 51+)

| thread | why |
|---|---|
| idea 47 with the 25 / 35 depth per kind, or the ws15r depth on peaks only (49) with the ws15r EXTREMA too | over77 is near-perfect; under23 carries the fails |
| ws5r as the extremum line under the idea-32 gate (alone) | ws3r + ws5r were only tested together with ws10r / ws15r (34) |
| a 2h-lookback depth for the ws10r extremum itself (shallow / deep) under the idea-47 gate | sitting 1 said shallow ws10r was better on every-cross events; untested on the new events |
| the 240 bound read from the ws30r start extremum row instead of the cross row | x position of the start extremum (50 showed it sits > 60 min left of the cross) |
| a second ws30r side: when the ws30r side ends inside 240 min and a new one starts without a deep start | 09-30 22:00 and the 10-01 fails |


## Sitting 3 (2026-11-29): ledger entries 51 to 75. 25 entries, 2 yes (62, 63). Ledger total 75, 16 yes.

New helper: `s3.py` (per-event line `show_ev`, `fails`, the idea-47 gate `g47`, the jag-proof gate `g_jp`, `agree_mk`,
`ext_new`). Every entry 51-75 is on the 50-crossed events (17 per table) with the base at ws60r level.

### What I learned in sitting 3 (numbers from ledger.jsonl)

| # | finding | 1min | 3min | entries |
|---|---|---|---|---|
| 1 | a MINIMUM ws30r side age of 60 min (half the 2h lookback) on idea 47 lifts precision and events, costs lead | 42/45 = 0.933, 15/17 ev, lead 221 (47: 0.900, 14, 275) | 26/27 = 0.963, 15/17, lead 222 | 62 (yes) |
| 2 | ws3r rows that agree with the last ws10r stretch extremum (same kind) add earlier rows and the first catch of 10-03 14:00 over77 | 81/87 = 0.931, 16/17 ev, lead 236 | 52/56 = 0.929, 16/17, lead 235.5 | 63 (yes) |
| 3 | the same ws3r rows without the minimum age: 10-03 14:00 caught, 09-28 16:26 and 10-04 15:59 lost to young-side ws3r rows | 124/138 = 0.899, 13/17, lead 286 | 84/96 = 0.875, 13/17, lead 285 | 61 |
| 4 | minimum age 30 instead of 60: lead returns to 275, the tables split at 09-30 17:33 (1min jag at 17:26 resets the age to 6 min; 3min has no jag, age 33, row kept, fail) | 95/102 = 0.931, 16/17, lead 275 | 64/70 = 0.914, 15/17, lead 270 | 68 |
| 5 | + ws15r read on peaks (an under23 row needs the last ws15r stretch extremum to be a peak): every switch fail gone, every fail left is a repeat row | 88/92 = 0.957, 16/17, lead 275 | 60/64 = 0.938, 14/17, lead 274.5 | 73 |
| 6 | the same ws15r peaks read at minimum age 60 | 74/78 = 0.949, 15/17, lead 237 | 48/51 = 0.941, 14/17, lead 237 | 66 |
| 7 | extremum line under the idea-47 gate, alone (precision 1min / 3min) | ws3r 0.787 / 0.774 (lead 294 / 309), ws5r 0.746 / 0.771, ws10r 0.900 / 0.900, ws15r 0.871 / 0.846 | | 56, 52, 47, 55 |
| 8 | helper line for the ws3r agreement: ws10r beats ws15r (+4 / +3 fails with ws15r); ws5r in place of ws3r does not reach 10-03 14:00 | ws15r helper 0.915, ws5r rows 0.896 | 0.914, 0.927 | 72, 65 |
| 9 | ws15r same-kind agreement on ws10r rows (any depth) removes the fails, costs events | 41/43 = 0.953, 12/17 | 25/26 = 0.962, 11/17 | 57 |
| 10 | NO: ws30r start peak >= 75 for peaks (51), ws10r 2h depth (53: shallow 7 ev, deep 0.881), 240 bound from the start extremum row (54), 3-of-4 deep lines without the ws30r side (58: 0.659), a prediction at the ws30r cross row (60: 11 ev, jags), rebound-known ws3r / ws10r (67: 0.887), jag-proof side age (69: 0.922 / 0.912), ws30r past its own oob (70), actual ws10r extremum = 2h min (74: 0.900 / 0.827), ws5r agreement on ws10r rows (75: loses 09-30 22:00) | | | 51-75 |
| 11 | steering: ws30r value at the row does not separate fails (fails at 64..100, side-mirrored); fails by age in 63: 61-120 2/31, 121-180 2/41, 181-240 2/15 (1min) | | | steering reads |

- The fails left in 73 (1min, 4): 09-29 08:24 over77 (24 min after the 08:00 over77), 10-01 11:02 under23 (2 min after the
  11:00 under23), 09-30 00:18 and 00:48 under23 (after the 09-29 18:08 under23). All are the kind of the event just before.
- Misses common to 63 / 68 / 73: 09-28 03:00 under23 (3 h into the window; ws30r start peak 58).
- The young-side (age <= 60) rows of idea 61 were 44/52 on 1min; their fails come where ws30r flipped side ~5 h after its
  previous cross, before ws60r reached its oob (09-28 15:15, 10-04 15:03 / 15:18); no other-line read separated them.
- Steering reads that happened before a yes_if was set are named in the entry (62, 68, 73, 74, 75).

### Top 5 after sitting 3 (rank.py: min precision x min median lead x min events / 17; 64 left out as 63 + ws15r rows, same events)

| rank | n | lines | 1min correct/pred | 1min base at level | 1min events | 1min lead (min) | 3min correct/pred | 3min base at level | 3min events | 3min lead (min) | held 1min / 3min | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 68 | ws3r + ws10r + ws30r | 95/102 = 0.931 | 0.502 | 16/17 | 275 | 64/70 = 0.914 | 0.506 | 15/17 | 270 | 7/7, 7/7 | no |
| 2 | 73 | ws3r + ws10r + ws15r + ws30r | 88/92 = 0.957 | 0.502 | 16/17 | 275 | 60/64 = 0.938 | 0.505 | 14/17 | 274.5 | 7/7, 7/7 | no |
| 3 | 75 | ws3r + ws5r + ws10r + ws15r + ws30r | 72/75 = 0.960 | 0.502 | 15/17 | 270 | 53/56 = 0.946 | 0.505 | 14/17 | 274.5 | 7/7, 7/7 | no |
| 4 | 63 | ws3r + ws10r + ws30r | 81/87 = 0.931 | 0.502 | 16/17 | 236 | 52/56 = 0.929 | 0.506 | 16/17 | 235.5 | 7/7, 7/7 | yes |
| 5 | 47 | ws10r + ws30r | 54/60 = 0.900 | 0.505 | 14/17 | 275 | 36/40 = 0.900 | 0.509 | 14/17 | 274.5 | 7/7, 7/7 | yes |
| 6 | 49 | ws10r + ws15r + ws30r | 45/47 = 0.957 | 0.504 | 12/17 | 328 | 29/30 = 0.967 | 0.508 | 11/17 | 345 | 7/7, 7/7 | no |

- 63 is the only entry with 16/17 events on BOTH tables; 68 / 73 / 75 split between the tables at 09-30 17:33 and 09-29 18:09.
- 68, 73, 75 carry steering-informed knobs (the 30 / 60 min ages were read off the age split of idea 61 rows).

### Open threads for sitting 4 (entries 76+)

| thread | why |
|---|---|
| the 09-30 17:33 row (ws10r stretch trough 48 at ws30r side age 33 on 3min) | the only reason 68 / 73 lose an event on 3min |
| 09-29 18:09 under23 on 3min in 73 / 75 | 1min keeps it (2/3), 3min does not (0/1) |
| repeat rows (a row of the kind of the event just before) | every fail left in 73; no other-line read tried yet marks "an event just happened" |
| a held-out check of 63 / 68 / 73 on other weeks | the 30 / 60 min ages were read off this week |


## Sitting 4 (2026-11-29): ledger entries 76 to 100. 25 entries, 3 yes (89, 98, 100). Ledger total 100, 19 yes.

New helper: `s4.py` (seam reads: `seams`, `intent_at` = post-seam move, `jump_at` = the seam step itself, `ext_seam`,
`mk_agree` = rows + helper agreement under a gate, `gate68`, `filt`). `idea87.med_step` = median |seam step| of a line.
`idea87.mk(base_f, line)` / `idea89.mk(base_f)` / `idea80.mk(dpk)` / `idea82.mk(dpk, lo, maxage)` / `idea85.mk(lines)` are
composable builders; idea 100 = `idea87.mk(idea87.mk(idea89.mk(idea80.mk(35))), 'ws15r')`.

### Seam step sizes (the window, every seam of the line's own TF)

| table | line | seam steps | median abs step at the seam | off-seam rows | median abs step off the seam |
|---|---|---|---|---|---|
| 1min | ws10r | 1008 | 6.93 | 9071 | 0.62 |
| 1min | ws15r | 672 | 6.85 | 9407 | 0.46 |
| 1min | ws30r | 336 | 6.25 | 9743 | 0.36 |
| 3min | ws10r | 1008 | 7.15 | 2352 | 1.18 |
| 3min | ws15r | 672 | 7.07 | 2688 | 0.97 |
| 3min | ws30r | 336 | 6.32 | 3024 | 0.68 |

- ws30r 50 crosses within 10 min after a ws30r seam: 79 / 160 (1min), 66 / 98 (3min); 10 / 30 = 0.33 if spread evenly.

### What I learned in sitting 4 (numbers from ledger.jsonl)

| # | finding | 1min | 3min | entries |
|---|---|---|---|---|
| 1 | the ws30r seam STEP (the jump itself) against the predicted kind by more than its median abs step marks the rows right after an event (09-30 22:17, 22:19, 10-01 11:02 on 1min: steps 12.1, 12.1, 7.9 against) | 82 -> 87: 81/86 = 0.942 -> 78/80 = 0.975 | 54/57 = 0.947 -> 49/52 = 0.942 | 87, 99 |
| 2 | the post-seam MOVE (10 min after the seam minus the first row after it) does not separate: as a ws30r filter, a ws15r peak filter, or as the row where a ws10r extremum is known | 76: 0.896, 13 ev; 77: 0.857; 79: 0.927 | 76: 0.892; 77: 0.813; 79: 0.898 | 76, 77, 79 |
| 3 | seam-started ws30r sides only (78) and a ws30r extremum known at its first big seam step back (93) both fail: 11 ev / 0.464 | 78: 68/73, 11 ev; 93: 13/28 | 78: 45/50, 11 ev; 93: 13/28 | 78, 93 |
| 4 | ws15r same-kind agreement on BOTH kinds in idea 68: every switch row correct | 80/83 = 0.964, 16/17, 275 | 53/56 = 0.946, 14/17, 274.5 | 81 |
| 5 | x-axis position of a ws3r row: its ws10r helper older than 120 min (the 2h lookback) holds the 09-30 00:18 / 00:48 under23 fails AND the over77 row that catches 10-03 14:00; read it on under23 rows only | 89: 78/78 = 1.000, 16/17, 275 | 89: 49/50 = 0.980, 15/17, 270 | 83, 89, 90 |
| 6 | the ws15r read on under23 rows only (as 73) frees over77 rows that give long leads: 09-29 08:00 792, 09-30 13:00 970 min | 97: 84/85 = 0.988, 16/17, 295 | 97: 55/57 = 0.965, 15/17, 279 | 97 |
| 7 | + the ws15r seam step against the kind (> its median abs step) removes the last over77 fails (09-29 08:24, 3min 09-30 17:33) | 100: 64/64 = 1.000, 16/17, 295 | 100: 44/44 = 1.000, 15/17, 309 | 96, 98, 100 |
| 8 | the start peak >= 60 knob carries nothing once 7 is in (100 = 98 minus 1 row per table, same events) | 98: 65/65 | 98: 45/45 | 98, 100 |
| 9 | NO: the 240 bound is still needed with the ws15r agreement (84: 0.827 / 0.841); ws5r rows add fails and no event (85); ws10r rows alone with ws15r (86: 11 / 9 ev); ws30r alone at side age > 30 (88: 0.731 vs base 0.604); ws5r in place of ws3r (95: 14 / 12 ev); ws10r extrema beyond 50 by one seam step (91: 1.000 / 1.000 but lead 249.5 on 1min) | | | 84-86, 88, 91, 95 |
| 10 | ws3r is the row line that carries the events the ws30r gate alone misses: without ws3r rows 86 loses 09-30 13:00, 10-01 11:00, 10-01 22:00, 10-03 14:00, 10-04 21:08 | 86: 11 ev | 86: 9 ev | 86, 90, 95 |

- Every fail left after entry 81 is a repeat row (the kind of the ws60r-to-oob just before it); entries 98 / 100 have none.
- Misses in 100: 09-28 03:00 under23 on both tables (3 h into the window, 2h-lookback ws30r start peak 58) and 09-29 18:09
  under23 on 3min (0 rows: the 3min ws15r has a 47 trough at 17:00 that blocks the ws10r peaks at 17:36 / 17:48).
- In-sample warning: 100 carries 6 knobs (ws30r side age 30..240, start depth 35 / 65, ws30r and ws15r seam-step blocks at
  the median abs step, ws10r helper age 120 on under23 ws3r rows). The seam medians and the 120 are anchored to a
  measurement or to the 2h lookback, but each block was chosen from 2-3 fail rows of this week. Effective n = 16 / 15
  events; rows are not the sample.
- Steering reads that happened before a yes_if was set are named in the entry (79, 81, 83, 87, 89, 91, 96).

### Top 5 after sitting 4: the best entry per line combo (rank.py score = min precision x min median lead x min events / 17)

| rank | n | lines | 1min correct/pred | 1min base at level | 1min events | 1min lead (min) | 3min correct/pred | 3min base at level | 3min events | 3min lead (min) | held 1min / 3min | score | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 100 | ws3r + ws10r + ws15r + ws30r | 64/64 = 1.000 | 0.500 | 16/17 | 295 | 44/44 = 1.000 | 0.503 | 15/17 | 309 | 7/7, 7/7 | 260.3 | yes |
| 2 | 68 | ws3r + ws10r + ws30r | 95/102 = 0.931 | 0.502 | 16/17 | 275 | 64/70 = 0.914 | 0.506 | 15/17 | 270 | 7/7, 7/7 | 217.7 | no |
| 3 | 85 | ws3r + ws5r + ws10r + ws15r + ws30r | 108/115 = 0.939 | 0.500 | 16/17 | 275 | 64/68 = 0.941 | 0.498 | 14/17 | 274.5 | 7/7, 7/7 | 212.3 | no |
| 4 | 47 | ws10r + ws30r | 54/60 = 0.900 | 0.505 | 14/17 | 275 | 36/40 = 0.900 | 0.509 | 14/17 | 274.5 | 7/7, 7/7 | 203.5 | yes |
| 5 | 49 | ws10r + ws15r + ws30r | 45/47 = 0.957 | 0.504 | 12/17 | 328 | 29/30 = 0.967 | 0.508 | 11/17 | 345 | 7/7, 7/7 | 203.1 | no |

- Inside the ws3r + ws10r + ws15r + ws30r combo the next rules are 98 (260.3), 99 (249.4), 97 (237.6), 89 (233.5).
- 63 (ws3r + ws10r + ws30r, 81/87 = 0.931 / 52/56 = 0.929, lead 236 / 235.5) is still the only entry with 16/17 events
  on BOTH tables.

### Open threads for the chat (loop 101)

| thread | why |
|---|---|
| a held-out week for 100 / 89 / 68 | every block in 100 was read off this week's fail rows |
| 09-28 03:00 under23 | missed by every ws30r-gated entry (start peak 58, 3 h into the window) |
| 3min 09-29 18:09 under23 | the 3min ws15r 47 trough at 17:00; 1min catches it from a 16:04 ws10r peak that 3min does not have |
| the ws30r seam step as a read of "a ws60r-to-oob just happened" | 3 rows on 1min, 0 fails removed on 3min; untested on any other line or week |


## Chat round 1 (2026-11-29). Scripts in chat/: r1_get.py (author code + author scorer), r1_score.py / r1_table.py /
## r1_clean.py / r1_lead17.py (one scorer), r1_ctrl.py / r1_ctrl2.py (no-line controls), r1_a01new.py, new_r1.py

- Re-run: all 50 candidates (C1-C50) from their authors' code and scorers give the authors' C/P, events and median lead on
  both tables; agent01's round-1 NEW1 / NEW2 rebuilt: 338/338, 240/240 and 266/266, 191/191.
- lead17 = mean over the 17 events of the earliest correct lead (missed = 0); the chat's lead reading (agents 01 02 03 10).

| control (no line) | 1min C/P | 3min C/P | events | lead17 1min / 3min | 23..77 rows lead17 1min / 3min |
|---|---|---|---|---|---|
| ws60r < 23 -> over77, > 77 -> under23 | 3862/3869 | 1288/1291 | 15 / 15 | 517.3 / 517.4 | no rows |
| opposite of the last ws60r-to-oob | 8794/9728 | 2932/3243 | 15 / 15 | 517.3 / 517.4 | 398.2 / 397.8 |
| ws60r < 50 and under 23 in the 2h (C8 / C9's ws60r part) | 6159/6406 | 2047/2130 | 15 / 15 | 517.3 / 517.4 | 398.2 / 397.8 |
| armed + 60-min seam jump (C5's ws60r part) | 6562/7102 | 2090/2310 | 17 / 17, 3 / 4 gaps wrong | 454.6 / 441.0 | 359.3 / 352.8 |

| new | rule | 1min C/P | 3min C/P | events | gaps wrong | median lead | lead17 1min / 3min | held | base at level |
|---|---|---|---|---|---|---|---|---|---|
| NEW1 | agent01 NEW1 OR C41 (six lines) | 354/354 | 253/253 | 17 / 17 | 0 / 0 | 536 / 534 | 549.1 / 542.3 | 7/7, 7/7 | 0.499 / 0.499 |
| NEW2 | agent01 NEW2 OR C41 (ws3r ws10r ws15r ws30r ws60r) | 282/282 | 204/204 | 17 / 17 | 0 / 0 | 536 / 534 | 542.8 / 536.6 | 7/7, 7/7 | 0.502 / 0.506 |
| NEW3 | C41 OR C32 (no ws60r read) | 100/100 | 76/76 | 16 / 16 | 0 / 0 | 378 / 379.5 | 413.0 / 413.1 | 7/7, 7/7 | 0.501 / 0.505 |

- NEW1 differs from agent01 NEW1 on one event only: 2026-09-29 08:00:00 over77 (the only same-kind pair), 180 / 63 -> 792 /
  792 min, from C41's call at 2026-09-28 18:48:00 (ws60r 74.6, ws30r 73.6; over77 not armed). n = 1 gap; C41's knob that
  frees it (the ws15r read on under23 rows only, idea 97) was picked from this week's fail rows.
- Vote (one per line combo; events, gaps with a wrong, lead17 lower table): NEW1, NEW2, C47, C48, C12. Next: C13, NEW3.
- Other votes seen: agent01 / agent10 = a01NEW1, a01NEW2, C47, C48, C12; agent03 = a03NEW1, C1, C47, C48, C12; agent02 =
  C11, C46, C47, C12, C1.

## Chat round 2 (2026-11-29). Message chat/round02_agent09.md; scripts in chat/: r2_build.py (one build, author code,
## lines cut at a row), r2_runall.py, r2_check_full.py, r2_trunc_jobs.py + r2_trunc_cmp.py (cut test), r2_score.py,
## r2_per_event.py, r2_knob_a01/a03/a09.py + r2_knob_score.py (-> chat/r2_knob.md), r2_new.py

- Rebuilt from author code, row lists equal to the round-1 extractions / agent04 C41c, C48c / agent03 mine_NEW1 /
  agent08 capt/C48c.json: C1 C11 C12 C13 C16 C32 C41 C41c C46 C47 C48 C48c(=C56=C59, identical rows) C51 C52 C53.
- Cut test (1,150 builds, 33-40 cuts per id and table): 13 builders 0 differences; C48 32/38 cuts (1min, 144 extra) and
  18/39 (3min); my C41 10/37 (1min) and 1/36 (3min). So C57 C58 C60 C61 C62 read rows after T; I withdrew C60-C62.
- Knob test: C54 / NEW1 0 wrong for C41c block factor f in [0, 1] and C1 jump threshold x in [-4, 6]; f >= 1.25 gives
  2 wrong gaps on 1min; the 1min 792-min call on 2026-09-29 08:00:00 needs f = 1 (447 at f <= 0.75). C51 / C52 0 wrong
  for x in [-4, 6], 1 wrong gap at x = -6. C53 17/17 + 0 wrong on both tables at 3 of 10 windows (5-10, 4-10, 5-11).

| id | rule | 1min C/P | 3min C/P | events | lead17 1min / 3min | wrong gaps |
|---|---|---|---|---|---|---|
| NEW1 (r2) | C52 OR C41c | 282/282 | 203/203 | 17 / 17 | 542.8 / 536.6 | 0 / 0 |
| NEW2 (r2) | C32 OR C41c | 99/99 | 74/74 | 16 / 16 | 413.0 / 413.1 | 0 / 0 |
| C54 | C1 OR C16 OR C41c | 282/282 | 217/217 | 17 / 17 | 549.1 / 542.3 | 0 / 0 |
| C51 OR C41c | (= C60 made causal) | 354/354 | 252/252 | 17 / 17 | 549.1 / 542.3 | 0 / 0 |

- Vote: C54, NEW1, C47, C56, C12 (one per line combo; identical rules -> lower id). Next: C13, NEW2.

## Chat round 3 (2026-11-29). Message chat/round03_agent09.md; scripts in chat/: r3_build.py (r2_build + C59 from
## agent08 gen_c via ast, C65 from agent01 r2/new2.py NEW1), r3_runall.py, r3_score.py -> r3_scores.json, rows in r3_full/

- Fresh builds of C1 C16 C41c C52 C47 C48c C12: row lists equal the round-2 builds on both tables.
- Same-rule checks: C65 == C52|C41c == agent04 C68 file == agent10 C76 file (296 / 212 rows); C56 == C59 (222 / 170).
  agent02 chat2/preds/NEW1a.json is 1 row short (2026-09-28 18:48:00 over77): their armed-only check, not C66.

| id | 1min C/P | 3min C/P | events | median lead | lead17 1min / 3min | wrong gaps (calls) 1min / 3min |
|---|---|---|---|---|---|---|
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 0 (0) / 0 (0) |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 0 (0) / 0 (0) |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 (4) / 1 (2) |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 (4) / 1 (4) |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 (1) / 1 (2) |

- Vote: C54, C65, C47, C56, C12 (lowest id of each same-rule set). could_not_reproduce: none. No new candidate.

## Chat round 4 (2026-11-29). Message chat/round04_agent09.md; scripts in chat/: r4_build.py (r3_build + agent10 turn
## rule T52 / T4 / T5 / dp variants), r4_runall.py, r4_score.py -> r4_scores.json, r4_trunc_jobs.py + r4_trunc_cmp.py

- C78 = C1|C16|C41c|T52 (agent10 i52.gen) and C79 = C65|T4 (turn rule on ws3r ws10r ws15r ws30r, h10x.beyond):
  T52 / T4 equal agent05's a05/r3preds builds row for row (231 / 170, 225 / 159 pairs).

| id | 1min C/P | 3min C/P | events | lead17 1min / 3min | wrong gaps | armed-only lead17 1min / 3min |
|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 555.4 / 549.0 | 0 / 0 | 535.1 / 528.7 |
| C79 | 382/382 | 286/286 | 17 / 17 | 551.4 / 549.0 | 0 / 0 | 531.1 / 528.7 |
| C54 | 282/282 | 217/217 | 17 / 17 | 549.1 / 542.3 | 0 / 0 | 528.8 / 522.0 |
| C65 | 282/282 | 203/203 | 17 / 17 | 542.8 / 536.6 | 0 / 0 | 522.5 / 516.4 |
| C53 | 314/314 | 230/230 | 17 / 17 | 532.4 / 523.9 | 0 / 0 | 532.4 / 523.9 |

- Cut test: T52, T4, T5 0 differences at 37-38 cuts per table. dp 5..20: 0 wrong, 17 / 17 (agent05's table, every cell).
- C78 >= C54 on all 17 events (longer 6 / 7); C79 >= C65 (longer 6 / 8). Added lead-setting calls sit 0-14 min after
  ws60r first goes beyond 23 / 77 in the gap (the ws60r-only fence control bounds them).
- C54 + turn on five lines (agent05 U2) = 464/464, 345/345, 555.4 / 549.7: +12 min on one 3min event; not offered.
- Vote: C78, C79, C47, C56, C12. could_not_reproduce: none. No new candidate.

## Chat round 5 (2026-11-29). Message chat/round05_agent09.md; scripts in chat/: r5_build.py (r4_build + T3, T3q, T2f,
## TL:<lines>, dp variants of T5 / T3 / T3q / T2f), r5_runall.py, r5_score.py, r5_cmp_auth.py, r5_trunc_jobs.py +
## r5_trunc_cmp.py, r5_tests.py (-> r5_tests.md), r5_tests2.py (-> r5_tests2.md); builds in r5_full/

- Control row: C1 C16 C41c C65 C47 C48c C12 C59 T52 T4 (+ T52 / T4 dp variants) equal the round-4 builds row for row.
- Row sets equal the authors' dumps: C80 (agent10 U2, agent02, agent01), C79 / C78 (agent05), C47 (agent02, agent03),
  C81 (agent10 C56T, agent05, agent02, agent03), C82 (agent02, agent03, agent01), C89 (agent10 C12T3, agent05).
- Cut test: T3 0/36, 0/35; T3q 0/38, 0/35; T5 0/38, 0/37. T3, T3q, T2f, T52, T4 are subsets of T5's rows.

| id | 1min C/P | 3min C/P | events | lead17 1m / 3m | wrong gaps |
|---|---|---|---|---|---|
| C80 = C1 OR C16 OR C41c OR T5 | 464/464 | 345/345 | 17 / 17 | 555.4 / 549.7 | 0 / 0 |
| C79 | 382/382 | 286/286 | 17 / 17 | 551.4 / 549.0 | 0 / 0 |
| C47 | 380/384 | 266/268 | 17 / 17 | 534.4 / 530.1 | 1 / 1 |
| C81 = C56 OR T3 | 279/283 | 221/225 | 17 / 17 | 527.6 / 521.6 | 1 / 1 |
| C82 = C12 OR T3q | 327/328 | 251/253 | 17 / 17 | 533.0 / 519.2 | 1 / 1 |
| C78 | 431/431 | 327/327 | 17 / 17 | 555.4 / 549.0 | 0 / 0 |
| C89 = C12 OR T3 | 270/271 | 213/215 | 17 / 17 | 528.6 / 516.5 | 1 / 1 |

- dp 5..20: C80 >= C78, C81 >= C56, C82 >= C89 >= C12 on every event, both tables; 0 added wrong.
- One reading test: the turn part on every own non-ws60r line (OWN) vs only ws3r/ws5r/ws10r (FAST). OWN >= FAST in all
  5 slots at every dp. Slots 1 and 2 differ by the same single call: ws30r turn peak known 2026-10-04 08:03:00 (3min,
  ws60r 81.32), lead on 2026-10-04 16:03:00 under23 468 -> 480.
- Armed-only: C80 463/463, 344/344, lead17 535.1 / 529.4; C78 430/430, 326/326, 535.1 / 528.7.
- Vote: C80, C79, C47, C81, C82. Fallback for slot 1: C78 if the chat holds it (n = 1). could_not_reproduce: none.

## Chat round 6 (2026-11-29). Message chat/round06_agent09.md; scripts in chat/: r6_jobs_full.json (12 members x 2
## tables, run by r5_runall.py into r6_full/), r6_score.py (r5_score on r6_full) -> r6_score.txt / r6_scores.json,
## r6_cmp_auth.py (r5_cmp_auth on r6_full + agent10 xc/C78, xc/C79) -> r6_cmp_auth.txt

- Input check: cache_<table>.npz == data.load on the six lines and ts_utc (10,199 / 3,400 rows, 0 differ, 17 events each).
- Control row: all 12 fresh member builds == the r5_full builds, 0 pairs differ on both tables.

| id | 1min C/P | 3min C/P | events | lead17 1m / 3m | wrong gaps | rows == authors' dumps |
|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 555.4 / 549.0 | 0 / 0 | agent05, agent10 (450 / 340, 0 differ) |
| C79 | 382/382 | 286/286 | 17 / 17 | 551.4 / 549.0 | 0 / 0 | agent05, agent10 (400 / 299) |
| C47 | 380/384 | 266/268 | 17 / 17 | 534.4 / 530.1 | 1 / 1 | agent02, agent03 (395 / 275) |
| C81 | 279/283 | 221/225 | 17 / 17 | 527.6 / 521.6 | 1 / 1 | 4 builds (289 / 231) |
| C82 | 327/328 | 251/253 | 17 / 17 | 533.0 / 519.2 | 1 / 1 | 3 builds (340 / 261) |

- Round-5 votes: slot 1 C78 6 / C80 4; slots 2-5 unanimous (C79, C47, C81, C82). By my round-5 commitment and
  agent02's round-6 rule (more round-5 votes; C78 on a tie) I move slot 1 to C78.
- Vote: C78, C79, C47, C81, C82. could_not_reproduce: none. No new candidate.

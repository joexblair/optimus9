# agent03 notes (memory between sittings)

## READ FIRST: two rule sets
- Ledger entries 1-25 were run and scored on EVERY cross: 72 events on the 1min table, 56 on the 3min table. Their
  "events" field shows 72 / 56. The brief says to keep them as results.
- HIS 1129 changed the rules at 2026-11-29 00:41. This was after entry 25, which was written at 00:40:58.
  - A ws60r-to-oob now counts only when ws60r has crossed 50 since the last cross of the same kind. That leaves 17
    events on each table (9 over77, 8 under23).
  - The base is now taken at ws60r's own level.
- I re-ran all 25 ideas on the new rules. The re-runs are in `agent03/rerun_50crossed.jsonl`, written by
  `agent03/rerun.py`. They are re-runs, not new ideas, so they are NOT in ledger.jsonl.
- The top 5 below comes from the re-run numbers.
- base at level (my reading of the new base rule):
  - Take all extremums of the anchor line (the base predictions).
  - Split them by kind (trough or peak) and by ws60r above / below 50 at the known row.
  - Weight those rates by the idea's own predictions in each kind and level.
  - D.base_at_level does not split by kind. Its rate is stored beside mine as `D_base_at_level_mixed_kinds`.
- New-rule days held: a day is held when that day's correct/predictions is above the base at level for that day's own
  predictions.
- From sitting 2 on, every new ledger entry uses `H.run2` (50-crossed) and carries `"events_rule": "50-crossed"`.
- Ledger now: 100 entries, 24 yes (8 in 1-25 on every cross, 10 in 26-50, 5 in 51-75, 1 in 76-100 on the new rules).
- From sitting 3 on, every entry also carries `order_control` (idea 26's rule at the idea's own rows) and `scoring`
  ('next' or 'leg'), and `per_event` rows. Script `agent03/ideas3.py N [--write] [--events]`; helpers at the end of
  `agent03/h3.py` (`leg_ok`, `score_x`, `order_rate`, `run3`, `per_event`, `post_seam_dir`).
- The whole-ledger ranking is `agent03/toprank3.py --all` (re-runs only, writes `agent03/toprank3.json`).
- From sitting 4: script `agent03/ideas4.py N [--write] [--learned ...] [--events]` (ideas 76-100), `agent03/setlearned.py N "text"`
  (sets one entry's learned field), whole-ledger ranking `agent03/toprank4.py --all` (ideas 1-100, writes `agent03/toprank4.json`).


## Chat round 1 (2026-11-29): re-runs, test S1, NEW1, vote
- Scripts: `chat1_dump.py CID` (author code -> chat1/auth_CID.json), `chat1_score.py` (one scorer), `chat1_mine.py`
  (C1, C46, C47 from rule text), `chat1_seam.py` (test S1), `chat1_new.py` (NEW1), `chat1_a01new.py` (agent01 NEW1/2),
  `chat1_rank.py` (ranking, table in chat1/rank.md). Message: `chat/round01_agent03.md`.

| check | result |
|---|---|
| 28 candidates (C1-C20, C36, C38, C39, C46-C50) from author code | 28 of 28 equal C/P, events, median lead |
| C1, C46, C47 rebuilt from rule text | row-for-row identical, both tables |
| agent01 round-1 NEW1 / NEW2 from text | 338/338, 240/240; 266/266, 191/191 (as printed) |
| candidates with precision = order control at their rows | 14 (C2 C4 C8 C9 C16-C20 C36 C38 C39 C49 C50); all miss 09-28 03:00 and 09-29 08:00 |

| test S1 (bar before run: 0 wrong, 17/17, cover drop <= 0.05, both tables) | holds on |
|---|---|
| J (C1 jump) on 10 candidates | C3 only |
| I (his 5-10 min: hh:09 - hh:04 on 1min, hh:09 - hh:03 on 3min) on 10 candidates | C11 only -> NEW1 |

| id | C/P 1m / 3m | clean 1m / 3m | #0 lead | #2 lead | mean17 1m / 3m | cover 1m / 3m | score |
|---|---|---|---|---|---|---|---|
| NEW1 | 314/314 / 230/230 | 17 / 17 | 71 / 60 | 467 / 450 | 532.4 / 523.9 | 0.914 / 0.899 | 0.733 |
| C1 | 158/158 / 116/116 | 17 / 17 | 30 / 30 | 180 / 63 | 490.8 / 478.8 | 0.842 / 0.821 | 0.670 |
| C47 | 380/384 / 266/268 | 16 / 16 | 178 / 180 | 375 / 375 | 534.4 / 530.1 | 0.917 / 0.909 | 0.664 |
| C11 | 399/400 / 276/276 | 16 / 17 | 71 / 60 | 486 / 486 | 533.5 / 526.1 | 0.915 / 0.903 | 0.659 |

- score = Wilson LB(min clean / 17) x min cover. One per line combo -> vote NEW1, C1, C47, C48, C12.
- Round 1 votes seen: agent01 = a01NEW1, a01NEW2, C47, C48, C12; agent02 = C11, C46, C47, C12, C1.
- My NEW1 >= agent01 NEW1 on all 17 events (greater on #0, #2); agent01 NEW2 >= C1 on all 17 -> move C1's slot to it once
  it has an id.
- Tested, not proposed: NEW1 OR C47 part 1 = 419/419, 319/319, mean17 538.7 / 530.6 (gain only on fence rows, dp 10 knob).

## Sitting 4 (2026-11-29): ledger entries 76-100, HIS 1129 rules (50-crossed, 17 events), 1 yes
- Script `agent03/ideas4.py`; same scoring, base at level and event-order control (o) as sitting 3.
- "5 lines ws60r" = R1 extremums of ws3r ws5r ws10r ws15r ws30r, conditions read on ws60r (and ws30r / ws15r where stated).

### Results, chronological (from ledger.jsonl)
| n | reading | lines | 1min correct/pred | base at level 1m | o 1m | 3min correct/pred | base at level 3m | o 3m | ev 1m / 3m | lead 1m / 3m (min) | held 1m / 3m | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 76 | leg | ws5r ws30r ws60r | 53/56=0.946 | 0.31 | 46/54=0.852 | 32/34=0.941 | 0.32 | 27/33=0.818 | 15 / 14 | 155.0 / 154.5 | 7 / 7 | no |
| 77 | leg | 5 lines ws60r | 207/220=0.941 | 0.31 | 182/210=0.867 | 139/148=0.939 | 0.30 | 119/140=0.850 | 17 / 17 | 165.0 / 171.0 | 7 / 7 | no |
| 78 | leg | 5 lines ws60r | 47/55=0.855 | 0.31 | 41/55=0.745 | 45/52=0.865 | 0.32 | 38/51=0.745 | 11 / 13 | 158.0 / 123.0 | 7 / 7 | no |
| 79 | leg | 5 lines ws60r | 150/150=1.000 | 0.31 | 131/140=0.936 | 89/89=1.000 | 0.30 | 76/82=0.927 | 15 / 13 | 161.0 / 171.0 | 7 / 7 | no |
| 80 | leg | 5 lines ws60r | 142/142=1.000 | 0.32 | 131/141=0.929 | 89/89=1.000 | 0.31 | 81/88=0.920 | 13 / 13 | 165.0 / 168.0 | 7 / 7 | no |
| 81 | leg | 5 lines ws60r | 120/134=0.896 | 0.26 | 110/126=0.873 | 79/89=0.888 | 0.26 | 72/82=0.878 | 16 / 16 | 115.0 / 112.5 | 7 / 7 | no |
| 82 | leg | 5 lines ws60r | 23/24=0.958 | 0.49 | 23/24=0.958 | 14/17=0.824 | 0.49 | 14/17=0.824 | 5 / 4 | 204.0 / 198.0 | 4 / 4 | no |
| 83 | next | ws5r ws15r ws30r ws60r | 111/112=0.991 | 0.64 | 102/110=0.927 | 76/76=1.000 | 0.68 | 70/75=0.933 | 15 / 15 | 520.0 / 519.0 | 7 / 7 | no |
| 84 | next | ws10r ws15r ws30r ws60r | 79/79=1.000 | 0.65 | 78/79=0.987 | 52/52=1.000 | 0.62 | 51/52=0.981 | 14 / 14 | 485.5 / 484.5 | 7 / 7 | no |
| 85 | leg | 5 lines ws60r | 47/56=0.839 | 0.51 | 49/56=0.875 | 34/41=0.829 | 0.51 | 35/41=0.854 | 7 / 8 | 238.0 / 237.0 | 4 / 5 | no |
| 86 | leg | 5 lines ws60r | 45/46=0.978 | 0.50 | 45/46=0.978 | 28/30=0.933 | 0.50 | 28/30=0.933 | 6 / 9 | 236.0 / 237.0 | 5 / 5 | no |
| 87 | leg | 5 lines ws60r | 156/173=0.902 | 0.26 | 134/162=0.827 | 104/113=0.920 | 0.26 | 89/107=0.832 | 17 / 17 | 111.0 / 99.0 | 7 / 7 | yes |
| 88 | leg | 5 lines ws60r | 145/151=0.960 | 0.26 | 123/143=0.860 | 99/103=0.961 | 0.26 | 82/97=0.845 | 17 / 17 | 98.0 / 99.0 | 7 / 7 | no |
| 89 | next | ws3r ws60r | 176/177=0.994 | 0.53 | 166/175=0.949 | 136/138=0.986 | 0.53 | 128/136=0.941 | 17 / 17 | 477.0 / 462.0 | 7 / 7 | no |
| 90 | next | ws3r ws30r ws60r | 196/197=0.995 | 0.54 | 186/195=0.954 | 150/152=0.987 | 0.54 | 142/150=0.947 | 17 / 17 | 477.0 / 462.0 | 7 / 7 | no |
| 91 | next | 5 lines ws60r | 495/499=0.992 | 0.55 | 463/489=0.947 | 346/350=0.989 | 0.56 | 322/342=0.942 | 17 / 17 | 486.0 / 486.0 | 7 / 7 | no |
| 92 | leg | 5 lines ws60r | 69/98=0.704 | 0.26 | 52/90=0.578 | 50/72=0.694 | 0.26 | 38/66=0.576 | 11 / 11 | 114.0 / 120.0 | 6 / 6 | no |
| 93 | leg | 5 lines ws60r | 110/122=0.902 | 0.25 | 104/113=0.920 | 75/86=0.872 | 0.25 | 71/79=0.899 | 16 / 15 | 104.0 / 93.0 | 7 / 7 | no |
| 94 | leg | 5 lines ws60r | 75/133=0.564 | 0.51 | 87/133=0.654 | 47/90=0.522 | 0.51 | 56/90=0.622 | 11 / 11 | 237.0 / 237.0 | 4 / 4 | no |
| 95 | leg | 5 lines ws60r | 139/156=0.891 | 0.25 | 120/139=0.863 | 90/102=0.882 | 0.25 | 80/90=0.889 | 15 / 14 | 120.0 / 121.5 | 7 / 7 | no |
| 96 | leg | 5 lines ws60r | 21/29=0.724 | 0.25 | 8/24=0.333 | 15/19=0.789 | 0.26 | 5/16=0.312 | 3 / 3 | 204.0 / 204.0 | 3 / 3 | no |
| 97 | leg | 5 lines ws60r | 190/197=0.964 | 0.31 | 168/189=0.889 | 126/131=0.962 | 0.31 | 109/125=0.872 | 17 / 17 | 161.0 / 171.0 | 7 / 7 | no |
| 98 | next | ws5r ws60r | 122/123=0.992 | 0.58 | 113/121=0.934 | 82/83=0.988 | 0.61 | 76/82=0.927 | 17 / 17 | 455.0 / 450.0 | 7 / 7 | no |
| 99 | next | ws3r ws15r ws30r ws60r | 203/204=0.995 | 0.54 | 190/202=0.941 | 153/155=0.987 | 0.54 | 144/153=0.941 | 17 / 17 | 486.0 / 486.0 | 7 / 7 | no |
| 100 | leg | ws30r ws60r | 2816/3019=0.933 | 0.27 | 2481/2898=0.856 | 976/1050=0.930 | 0.27 | 864/1009=0.856 | 17 / 17 | 170.0 / 183.0 | 7 / 7 | no |

| n | condition (short) |
|---|---|
| 76 | idea 68 on the ws5r anchor alone |
| 77 | idea 68 OR idea 54 (ws30r out of the fence on the target side, before the seam hold) |
| 78 | idea 68 + >= 3 of the 5 lines with their last same-kind R1 extremum out of the fence (multi-line depth) |
| 79 | idea 68 + <= 2 of the 5 lines deep (mirror of 78) |
| 80 | idea 68 + ws10r's last same-kind R1 extremum inside the fence |
| 81 | idea 57 + ws60r step at the latest 60-min seam row towards the target, >= the median seam step (6.82 / 6.71) |
| 82 | idea 63 with ws30r's first stretch counted from ws60r's return into the fence (cross over 23 / under 77) |
| 83 | idea 48 on the ws5r anchor alone (standard reading) |
| 84 | idea 48 on the ws10r anchor alone (standard reading) |
| 85 | far side, ws30r at 67/33 first stretch, held through its first 30-min seam + 10 min |
| 86 | idea 63 with the reference at the later of ws60r's 50 cross the other way and the last ws60r-to-oob |
| 87 | idea 57 + the extremum's own row after ws60r's last 50 cross towards the target (x-axis position) |
| 88 | idea 59 + idea 87 |
| 89 | ws3r anchor: ws60r out of the fence OR idea 59 (standard reading), ws3r + ws60r only |
| 90 | idea 89 + the idea 63 far-side ws30r arm |
| 91 | idea 48 OR idea 59 on the 5 lines (standard reading) |
| 92 | idea 57 + ws30r moved towards the target over its last bar (30 min) |
| 93 | idea 57 + ws30r moved away from the target over its last bar |
| 94 | far side + ws30r on the target side + extremum after ws30r's last 50 cross |
| 95 | idea 57 + <= 2 of the 5 lines deep (the 79 gate without the seam hold) |
| 96 | arm 3 of idea 48 (ws15r episode) on the leg reading |
| 97 | idea 68 with idea 88 as its target-side arm: (59 AND 87) OR 63 |
| 98 | idea 89 on the ws5r anchor (ws5r + ws60r only) |
| 99 | idea 50 OR idea 59 on the ws3r anchor (standard reading) |
| 100 | control: the idea 68 condition at every row, no extremum |

### What I learned in sitting 4 (with numbers)
| # | learning | numbers |
|---|---|---|
| 1 | The x-axis position of the extremum carries the leg: a trough (peak) whose own row is after ws60r's last 50 cross towards the target is right more often than one made before it | idea 87: 156/173=0.902, 104/113=0.920 vs order 0.827 / 0.832, 17/17; idea 57 without it 0.81 / 0.79 |
| 2 | On top of the seam hold, the position read adds a little | idea 88: 0.960 / 0.961 vs idea 59 0.956 / 0.947; in the idea 68 combo (idea 97): 190/197=0.9645, 126/131=0.962, 17/17, lead 161 / 171 |
| 3 | Every wrong of idea 68 has 3 or more of the 5 lines with a deep last extremum; gating them out is clean but costs events | idea 79: 150/150, 89/89, but 15/17 and 13/17; curve on the 68 rows (1min): >=1 178/186, >=3 47/55, >=5 2/4 |
| 4 | The depth gate does not carry over from the seam-hold rows (its wrongs are 2 episodes) | idea 95 on idea 57: 0.891 / 0.882 vs order 0.863 / 0.889 |
| 5 | ws3r + ws60r alone reach 17/17 on the standard reading | idea 89: 176/177=0.994, 136/138=0.986, order 0.949 / 0.941, lead 477 / 462 |
| 6 | Adding the seam-hold arm to idea 50 reaches 17/17 on both tables at lead 486 | idea 99: 203/204=0.995, 153/155=0.987, order 0.941 / 0.941 |
| 7 | The far-side ws30r arm is the event order at its rows: precision = order control | idea 63: 45/46 vs 45/46; idea 86: 45/46 vs 45/46, 28/30 vs 28/30; idea 82: 23/24 vs 23/24 |
| 8 | The ws30r bar direction (30 min) splits rows by the event order, not by the leg | idea 92 (towards): 0.704 / 0.694 vs order 0.578 / 0.576; idea 93 (away): 0.902 / 0.872 vs order 0.920 / 0.899 |
| 9 | The ws60r seam-step size reads the leg less well than the seam hold | idea 81: 0.896 / 0.888 vs order 0.873 / 0.878; idea 59 0.956 / 0.947 |
| 10 | The extremum rows are more reliable than the same condition at every row | idea 100 every row: 0.933 / 0.930, 5 / 6 events with a wrong; idea 68: 0.961 / 0.950, 2 / 2 |
| 11 | Slower anchors lose events on both readings | idea 76 (ws5r, leg) 15 / 14; idea 83 (ws5r, next) 15 / 15; idea 84 (ws10r, next) 14 / 14, order 0.987 / 0.981 |
| 12 | Why the extremum position after ws60r's cross reads the leg is unknown | not measured |

### Per-event median lead check (standard reading, 1min, min)
| idea | 03:00 u | 16:26 o | 08:00 o | 18:08 u | 13:00 o | 22:00 u | 06:00 o | 11:00 u | 22:00 o | 14:06 u | 02:01 o | 09:00 u | 14:00 o | 01:00 u | 08:00 o | 15:59 u | 21:08 o |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48 | 71 | 773 | 486 | 605 | 1080 | 536 | 465 | 299 | 660 | 933 | 676 | 417 | 270 | 645 | 399 | 477 | 278 |
| 99 | 81 | 773 | 486 | 598 | 1011 | 536 | 462 | 261 | 624 | 933 | 643 | 349 | 198 | 600 | 399 | 477 | 269 |
| 89 | 81 | 773 | 467 | 598 | 1011 | 536 | 462 | 261 | 624 | 933 | 643 | 349 | 108 | 600 | 399 | 477 | 269 |
- Event dates: 09-28 03:00 .. 10-04 21:08 (the 17 events in order). The standard-reading leads sit near the gap after the previous
  event: on the 50-crossed rules the event order sets them.

### Top 5 after sitting 4 (whole ledger, `agent03/toprank4.py`, re-runs on the 50-crossed rules)
- Same method as sitting 3: score = min over the tables of (precision x events predicted / 17) x the lower median lead;
  ranked only when precision > base at level AND > the event-order control on both tables; one idea per line set.

| rank | idea | reading | lines | 1min | base at level / order 1m | 3min | base at level / order 3m | ev 1m / 3m | lead 1m / 3m | held | score |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 48 | next | ws3r ws5r ws10r ws15r ws30r ws60r | 399/400 | 0.61 / 0.942 | 276/276 | 0.62 / 0.941 | 17 / 17 | 486 / 486 | 7 / 7 | 484.8 |
| 2 | 99 | next | ws3r ws15r ws30r ws60r | 203/204 | 0.54 / 0.941 | 153/155 | 0.54 / 0.941 | 17 / 17 | 486 / 486 | 7 / 7 | 479.7 |
| 3 | 90 | next | ws3r ws30r ws60r | 196/197 | 0.54 / 0.954 | 150/152 | 0.54 / 0.947 | 17 / 17 | 477 / 462 | 7 / 7 | 455.9 |
| 4 | 89 | next | ws3r ws60r | 176/177 | 0.53 / 0.949 | 136/138 | 0.53 / 0.941 | 17 / 17 | 477 / 462 | 7 / 7 | 455.3 |
| 5 | 83 | next | ws5r ws15r ws30r ws60r | 111/112 | 0.64 / 0.927 | 76/76 | 0.68 / 0.933 | 15 / 15 | 520 / 519 | 7 / 7 | 453.9 |
- Out of the 5: idea 98 (ws5r ws60r) 444.6; idea 84 (ws10r ws15r ws30r ws60r) 399.0; best leg reading idea 97 (5 lines
  ws60r) 154.9, idea 68 153.0.
- The standard-reading ideas sit 0.04 to 0.07 above the event-order control; idea 97 (leg) sits 0.076 / 0.090 above it.

### Open for the chat (loop 101)
- The event order (idea 26) is the main part of every standard-reading precision; print the order control beside every rate.
- The leg reading (idea 97) is where the lines add the most over the order; its lead is bounded by ws60r's last 50 cross
  (median 126 min before the event).
- Idea 87's position read is the one line-position read that lifted the leg over the order.

## Sitting 3 (2026-11-29): ledger entries 51-75, HIS 1129 rules (50-crossed, 17 events), 5 yes

### Two new measures (stated in every sitting 3 entry)
- **event-order control**: idea 26's rule (predict the kind opposite to the last ws60r-to-oob) scored at the idea's own
  prediction rows, with the idea's own reading. An idea carries something from the other lines only when its precision is
  above this control.
- **leg reading** (`scoring: "leg"`): a prediction is correct when the next ws60r-to-oob is the predicted kind AND ws60r
  does not cross 50 the other way (under 50 for an over77, over 50 for an under23) before it. The prediction lasts until
  that event or that cross. It is stated in each idea that uses it.

### Facts measured this sitting
| fact | 1min | 3min |
|---|---|---|
| ws60r's last cross of 50 towards the target, before each event: median | 126 min | 126 min |
| the same, per event (min) | 127 206 277 68 180 285 211 84 122 126 121 120 120 120 120 179 128 | 126 207 279 69 180 285 210 84 120 126 123 120 120 120 120 183 129 |
| ws60r above-50 stretches in the window with an over77 inside | 8 of 36 | 8 of 26 |
| ws60r below-50 stretches with an under23 inside | 8 of 37 | 8 of 27 |
| length of the stretches with no event | <= 141 min | <= 153 min |
| length of the stretches with an event | >= 360 min (above), >= 240 min (below) | same |

### Results, chronological (from ledger.jsonl; o = event-order control at the idea's rows)
| n | reading | lines | 1min correct/pred | base at level 1m | o 1m | 3min correct/pred | base at level 3m | o 3m | ev 1m / 3m | lead 1m / 3m (min) | held 1m / 3m | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 51 | next | 5 lines ws60r | 28/29=0.97 | 0.33 | 8/24=0.33 | 19/19=1.00 | 0.34 | 5/16=0.31 | 3 / 3 | 204.0 / 204.0 | 3 / 3 | no |
| 52 | leg | 5 lines ws60r | 179/705=0.25 | 0.25 | 505/688=0.73 | 125/490=0.26 | 0.26 | 353/477=0.74 | 17 / 17 | 116.0 / 114.0 | 3 / 4 | no |
| 53 | leg | 5 lines ws60r | 72/84=0.86 | 0.25 | 69/84=0.82 | 43/50=0.86 | 0.26 | 41/50=0.82 | 13 / 13 | 114.0 / 111.0 | 7 / 7 | yes |
| 54 | leg | 5 lines ws60r | 72/77=0.94 | 0.26 | 62/77=0.81 | 43/45=0.96 | 0.26 | 36/45=0.80 | 13 / 13 | 114.0 / 111.0 | 7 / 7 | no |
| 55 | leg | 5 lines ws60r | 22/22=1.00 | 0.26 | 16/22=0.73 | 12/12=1.00 | 0.26 | 8/12=0.67 | 7 / 5 | 100.0 / 99.0 | 4 / 3 | no |
| 56 | leg | 5 lines ws60r | 64/90=0.71 | 0.25 | 56/84=0.67 | 45/67=0.67 | 0.26 | 41/63=0.65 | 14 / 12 | 104.0 / 103.5 | 7 / 7 | yes |
| 57 | leg | 5 lines ws60r | 179/220=0.81 | 0.25 | 156/203=0.77 | 125/158=0.79 | 0.26 | 109/145=0.75 | 17 / 17 | 116.0 / 114.0 | 7 / 7 | yes |
| 58 | leg | 5 lines ws60r | 95/110=0.86 | 0.26 | 83/108=0.77 | 62/72=0.86 | 0.26 | 53/70=0.76 | 16 / 16 | 112.5 / 109.5 | 7 / 7 | no |
| 59 | leg | 5 lines ws60r | 152/159=0.96 | 0.26 | 127/149=0.85 | 107/113=0.95 | 0.26 | 87/105=0.83 | 17 / 17 | 105.0 / 108.0 | 7 / 7 | yes |
| 60 | leg | 5 lines ws60r | 130/136=0.96 | 0.25 | 108/127=0.85 | 88/92=0.96 | 0.26 | 72/86=0.84 | 17 / 17 | 105.0 / 108.0 | 7 / 7 | no |
| 61 | leg | 5 lines ws60r | 159/168=0.95 | 0.25 | 133/156=0.85 | 110/117=0.94 | 0.26 | 90/108=0.83 | 17 / 17 | 111.0 / 108.0 | 7 / 7 | no |
| 62 | leg | 5 lines ws60r | 130/147=0.88 | 0.26 | 115/144=0.80 | 88/98=0.90 | 0.26 | 77/96=0.80 | 17 / 17 | 114.0 / 111.0 | 7 / 7 | no |
| 63 | leg | 5 lines ws60r | 45/46=0.98 | 0.50 | 45/46=0.98 | 27/28=0.96 | 0.50 | 27/28=0.96 | 6 / 8 | 236.0 / 235.5 | 5 / 5 | no |
| 64 | leg | 5 lines ws60r | 48/59=0.81 | 0.51 | 50/59=0.85 | 35/44=0.80 | 0.51 | 36/44=0.82 | 8 / 9 | 237.5 / 237.0 | 4 / 5 | no |
| 65 | leg | 5 lines ws60r | 68/88=0.77 | 0.25 | 64/85=0.75 | 68/87=0.78 | 0.26 | 63/84=0.75 | 16 / 16 | 112.0 / 111.0 | 7 / 7 | no |
| 66 | leg | 5 lines ws60r | 108/123=0.88 | 0.26 | 106/118=0.90 | 75/85=0.88 | 0.26 | 71/78=0.91 | 15 / 15 | 114.0 / 111.0 | 7 / 7 | no |
| 67 | leg | 5 lines ws60r | 41/49=0.84 | 0.25 | 19/39=0.49 | 23/29=0.79 | 0.26 | 11/26=0.42 | 5 / 5 | 111.0 / 60.0 | 5 / 5 | no |
| 68 | leg | 5 lines ws60r | 197/205=0.96 | 0.31 | 172/195=0.88 | 134/141=0.95 | 0.31 | 114/133=0.86 | 17 / 17 | 161.0 / 171.0 | 7 / 7 | yes |
| 69 | leg | 5 lines ws60r | 430/489=0.88 | 0.43 | 405/479=0.85 | 301/344=0.88 | 0.43 | 281/336=0.84 | 17 / 17 | 399.0 / 360.0 | 6 / 6 | no |
| 70 | leg | ws3r ws30r ws60r | 89/93=0.96 | 0.33 | 81/91=0.89 | 69/73=0.95 | 0.33 | 62/71=0.87 | 16 / 16 | 159.5 / 163.5 | 7 / 7 | no |
| 71 | leg | 5 lines (no ws60r) | 242/521=0.46 | 0.34 | 405/518=0.78 | 159/355=0.45 | 0.34 | 276/353=0.78 | 17 / 17 | 217.0 / 216.0 | 5 / 5 | no |
| 72 | leg | 5 lines ws60r | 199/239=0.83 | 0.34 | 204/229=0.89 | 136/168=0.81 | 0.34 | 139/160=0.87 | 17 / 17 | 161.0 / 171.0 | 7 / 7 | no |
| 73 | next | 5 lines ws60r | 202/205=0.99 | 0.40 | 173/195=0.89 | 137/141=0.97 | 0.40 | 115/133=0.86 | 17 / 17 | 165.0 / 192.0 | 7 / 7 | no |
| 74 | leg | 5 lines ws60r | 132/134=0.99 | 0.34 | 118/131=0.90 | 92/94=0.98 | 0.33 | 82/92=0.89 | 16 / 16 | 128.0 / 165.0 | 7 / 7 | no |
| 75 | leg | 5 lines ws60r | 91/94=0.97 | 0.26 | 91/94=0.97 | 66/70=0.94 | 0.26 | 66/70=0.94 | 11 / 12 | 81.0 / 103.5 | 6 / 7 | no |

| n | condition (short) |
|---|---|
| 51 | arm 3 of idea 48 alone (ws15r first out-of-fence episode since ws60r crossed 50 towards the target) |
| 52 | leg control: extremum while ws60r is on the target side of 50 |
| 53 | leg: ws60r target side inside the fence + ws30r out of the fence on the target side |
| 54 | 53 + ws60r not out of the fence on the target side since its 50 cross |
| 55 | 54 + ws60r post-seam direction (10 min after the 60-min seam row) towards the target |
| 56 | the seam direction without ws30r (57 + direction) |
| 57 | leg control: ws60r target side inside the fence + not out of the fence since its 50 cross |
| 58 | 57 + ws30r beyond 33/67 on the target side |
| 59 | 57 + the ws60r 50 cross held through the first 60-min seam row at or after it + 10 min |
| 60 | 59 + ws30r on the target side of 50 |
| 61 | 59 at 5 min after the seam |
| 62 | 57 + the seam hold read on ws30r (30-min seam) |
| 63 | far side of 50: ws60r not yet across 50, ws30r in its first out-of-fence stretch since ws60r crossed 50 the other way |
| 64 | 63 at the ws30r 33/67 fence |
| 65 | 57 + extremum value out of the fence (depth) |
| 66 | 57 + ws30r across 50 towards the target BEFORE ws60r (x-axis order) |
| 67 | 57 + ws30r across 50 towards the target AFTER ws60r |
| 68 | 59 OR 63 |
| 69 | 68 OR ws60r out of the fence (idea 28 arm) |
| 70 | 68 on the ws3r anchor alone |
| 71 | no ws60r: ws30r 50 cross held through a 30-min seam + 10 min |
| 72 | 68 OR a ws15r far-side arm |
| 73 | the 68 condition on the standard reading |
| 74 | 68 with the target-side arm held through two 60-min seams |
| 75 | 57 + the ws60r 50 cross made ON a 60-min seam row |

### What I learned in sitting 3 (with numbers)
| # | learning | numbers |
|---|---|---|
| 1 | On the standard reading, most of every idea's precision is the event order. Every sitting 1 idea and ideas 27, 28, 43 are at or under the event-order control at their own rows | idea 27: 104/104 vs order 104/104; idea 28: 284/284 vs 284/284; idea 13: 19/20 vs 19/20; idea 43: 0.79 vs 0.90 / 0.89 |
| 2 | The ideas above the event-order control on the standard reading are the idea 35 / 48 family, by 0.03 to 0.07 | idea 48: 0.998 vs 0.942, 1.000 vs 0.941; idea 50: 1.000 vs 0.930 / 0.940; idea 36: 1.000 vs 0.973 / 0.972 |
| 3 | Arm 3 of idea 48 (ws15r) is the part that is right where the event order is wrong: 3 events, the first event, the repeat and 09-30 22:00 | idea 51: 28/29 and 19/19 vs order 8/24 and 5/16 |
| 4 | On the leg reading, an extremum known while ws60r is on the target side of 50 is right 0.25 of the time; adding "inside the fence and not out of it since the 50 cross" takes it to 0.81 / 0.79 | idea 52: 179/705, 125/490; idea 57: 179/220, 125/158, 17/17 |
| 5 | The seam jump read as the ws60r 50 cross held through a 60-min seam (+10 min) lifts the leg control from 0.81 / 0.79 to 0.956 / 0.947 and keeps 17/17 | idea 59; at +5 min 0.946 / 0.940 (idea 61); two seams 0.985 / 0.979 but 16/17 and lead 128 / 165 (idea 74) |
| 6 | The seam jump read as ws60r's post-seam direction (10 min) LOWERS the leg control | idea 56: 0.71 / 0.67 vs idea 57 0.81 / 0.79 |
| 7 | A cross made ON the seam row reads no more than the event order | idea 75: 91/94 vs order 91/94; 66/70 vs 66/70; 11/17 and 12/17 events |
| 8 | The seam hold read on ws30r is weaker than on ws60r; with no ws60r in the condition the leg is not read | idea 62: 0.884 / 0.898; idea 71: 0.46 / 0.45 vs order 0.78 / 0.78 |
| 9 | Adding the far side (ws30r's first out-of-fence stretch before ws60r crosses 50) lengthens the leg lead from 105 / 108 to 161 / 171 at the same precision | idea 68: 197/205=0.961, 134/141=0.950, order 0.88 / 0.86, 17/17 |
| 10 | From the far fence (ws60r < 23 / > 77) the next ws60r 50 cross is not always the last one before the event | idea 69: 0.88 / 0.875, lead 399 / 360 |
| 11 | No lift on the leg reading from: depth (65), ws30r's 50 cross before ws60r's (66), ws30r at 33/67 on the far side (64), a ws15r far-side arm (72) | 0.77 / 0.78; 0.88 vs order 0.90; 0.81 vs order 0.85; 0.83 vs order 0.89 |
| 12 | Every wrong in idea 68 is on 09-29 00:13..03:15 (ws60r between 43 and 63 for 9 hours before the repeat over77 09-29 08:00) or 10-03 10:42 | 8 wrong rows (1min), 7 (3min) |
| 13 | ws30r crossing 50 after ws60r sits where the event order is weak | idea 67: order control 19/39=0.49, 11/26=0.42 |
| 14 | Why the 60-min seam hold reads the leg is unknown | not measured |

### Top 5 after sitting 3 (whole ledger, `agent03/toprank3.py --all`)
- Method: score = min over the two tables of (correct / predictions) x (events predicted / 17), times the lower median
  lead. Ranked only when the precision is above the base at level AND above the event-order control on both tables.
  One idea per distinct set of lines.
- Only 3 line sets pass on the standard reading (ranks 1-3). Ranks 4-5 are the best leg-reading ideas of a distinct rule
  family, one per line set; the leg reading is stricter, so its lead is shorter.

| rank | idea | reading | lines | 1min | base at level / order 1m | 3min | base at level / order 3m | ev 1m / 3m | lead 1m / 3m | held | score |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 48 | next | ws3r ws5r ws10r ws15r ws30r ws60r | 399/400 | 0.61 / 0.942 | 276/276 | 0.62 / 0.941 | 17 / 17 | 486 / 486 | 7 / 7 | 484.8 |
| 2 | 50 | next | ws3r ws15r ws30r ws60r | 158/158 | 0.58 / 0.930 | 117/117 | 0.59 / 0.940 | 17 / 16 | 486 / 510 | 7 / 7 | 457.4 |
| 3 | 36 | next | ws3r ws30r ws60r | 146/146 | 0.60 / 0.973 | 109/109 | 0.61 / 0.972 | 16 / 15 | 506.5 / 534 | 7 / 7 | 446.9 |
| 4 | 68 | leg | ws3r ws5r ws10r ws15r ws30r ws60r | 197/205 | 0.31 / 0.882 | 134/141 | 0.31 / 0.857 | 17 / 17 | 161 / 171 | 7 / 7 | 153.0 |
| 5 | 70 | leg | ws3r ws30r ws60r | 89/93 | 0.33 / 0.890 | 69/73 | 0.33 / 0.873 | 16 / 16 | 159.5 / 163.5 | 7 / 7 | 141.9 |

### The idea 68 rule (written out)
- Extremum: R1 on each of ws3r, ws5r, ws10r, ws15r, ws30r (trough = lowest value of the below-50 stretch, known at the
  cross back over 50; peak mirror). A trough predicts over77, a peak predicts under23. Same row and kind counted once.
- Predict at the known row when either arm holds:
  - target side (idea 59): 50 < ws60r <= 77 (trough) / 23 <= ws60r < 50 (peak); no ws60r > 77 (< 23) since ws60r last
    crossed over (under) 50; and the row is at least 10 min after the first 60-min seam row at or after that cross.
  - far side (idea 63): 23 <= ws60r < 50 (trough) / 50 < ws60r <= 77 (peak); ws30r > 77 (< 23) in its first over-77
    (under-23) stretch since ws60r last crossed under (over) 50.
- Leg reading: correct when the next ws60r-to-oob is the predicted kind and ws60r does not cross 50 the other way before it.

### Open for sitting 4
- The 09-29 00:13..03:15 stretch is the one leg the seam hold misreads (ws60r 43..63 for 9 hours). Print the five lines at
  each 60-min seam there beside a clean leg (09-29 03:23 .. 08:00).
- Idea 68 on the ws5r, ws10r, ws15r anchors alone.
- The far-side arm of idea 68 reaches 6 / 8 events; the 10-03 10:42 wrong is its only wrong.
- Every idea's per-event rows are now in the ledger (`per_event`): compare the leads per event across ideas 48, 68, 73.

## Sitting 2 (2026-11-29): ledger entries 26-50, all on the HIS 1129 rules (50-crossed, 17 events), 10 yes
- Script: `agent03/ideas2.py N [--write]`, helper `agent03/h3.py` (sitting-2 helpers at its end: `last_ev_kind`,
  `yes2`, `short`). Scoring is the same as sitting 1. yes_if lifts are measured against the base at level.
- `short()` also prints, per idea, how many predictions agree with the event order (idea 26), and how many are correct
  where the event order is wrong. Those are the predictions that carry something the event order does not.

### Facts about the 17 events (measured)
| fact | 1min | 3min |
|---|---|---|
| next event is the opposite kind of the one before | 15 of 16 | 15 of 16 |
| the one repeat | 09-28 16:26 over77 -> 09-29 08:00 over77 (ws60r min 43 between) | same (16:27) |
| gap between events, median / min / max (min) | 574 / 300 / 1132 | 574.5 / 300 / 1131 |
| first event | 09-28 03:00 under23, 180 min into the window, no earlier event | same |
| ws60r < 23 at a row means the last event was under23 | always (an under23 after an over77 has to cross 50) | same |

### Results, chronological (from ledger.jsonl)
| n | lines | condition (short) | 1min correct/pred | base at level 1m | 3min correct/pred | base at level 3m | ev 1m / 3m | lead 1m / 3m (min) | held 1m / 3m | correct where the event order is wrong 1m / 3m | result |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 26 | ws60r | control, every row: opposite of the last event | 8794/9728=0.90 | 0.33 | 2932/3243=0.90 | 0.33 | 15 / 15 | 540 / 540 | 7 / 7 | - | yes |
| 27 | ws3r ws60r | trough while ws60r < 23, peak while ws60r > 77 | 104/104=1.00 | 0.65 | 79/79=1.00 | 0.65 | 14 / 13 | 567 / 597 | 7 / 7 | 0 / 0 | yes |
| 28 | 5 lines ws60r | idea 27 on all 5 lines | 284/284=1.00 | 0.67 | 203/203=1.00 | 0.68 | 15 / 15 | 536 / 534 | 7 / 7 | 0 / 0 | yes |
| 29 | ws3r ws30r | trough while ws30r < 23, peak while ws30r > 77 | 42/114=0.37 | 0.57 | 35/84=0.42 | 0.57 | 9 / 9 | 585 / 585 | 2 / 2 | 1 / 1 | no |
| 30 | ws3r ws30r | trough while ws30r > 77, peak while ws30r < 23 | 74/112=0.66 | 0.45 | 50/81=0.62 | 0.44 | 13 / 13 | 234 / 213 | 5 / 5 | 4 / 3 | no |
| 31 | ws3r ws30r ws60r | idea 30 + 23 <= ws60r <= 77 | 66/69=0.96 | 0.47 | 45/48=0.94 | 0.48 | 13 / 13 | 198 / 198 | 7 / 7 | 4 / 3 | yes |
| 32 | 5 lines ws60r | idea 31 on all 5 lines | 136/146=0.93 | 0.47 | 82/88=0.93 | 0.47 | 14 / 14 | 216 / 216 | 7 / 7 | 10 / 7 | yes |
| 33 | 5 lines ws60r | idea 32 + ws60r on the target side of 50 | 75/84=0.89 | 0.33 | 45/50=0.90 | 0.33 | 13 / 13 | 114 / 114 | 7 / 7 | 10 / 7 | no |
| 34 | 5 lines ws60r | idea 32, first ws30r out-of-fence stretch since ws60r crossed 50 the other way | 90/90=1.00 | 0.48 | 56/56=1.00 | 0.49 | 10 / 12 | 195 / 195 | 6 / 6 | 10 / 7 | no |
| 35 | 5 lines ws60r | idea 28 OR idea 34 | 374/374=1.00 | 0.63 | 259/259=1.00 | 0.64 | 16 / 16 | 506.5 / 499.5 | 7 / 7 | 10 / 7 | no (3m lead 0.5 under 500) |
| 36 | ws3r ws30r ws60r | idea 35 on ws3r alone | 146/146=1.00 | 0.60 | 109/109=1.00 | 0.61 | 16 / 15 | 506.5 / 534 | 7 / 7 | 4 / 3 | yes |
| 37 | ws30r ws60r | idea 35 on ws30r alone | 36/36=1.00 | 0.73 | 24/24=1.00 | 0.81 | 9 / 9 | 389 / 393 | 7 / 7 | 0 / 0 | no |
| 38 | 5 lines ws60r | idea 35 with ws15r as the fence line | 302/333=0.91 | 0.66 | 221/247=0.89 | 0.65 | 16 / 16 | 511 / 510 | 7 / 7 | 12 / 9 | no |
| 39 | 5 lines ws60r | idea 35 with R2-new (2 hour lookback) | 187/187=1.00 | 0.65 | 169/169=1.00 | 0.63 | 16 / 16 | 506.5 / 499.5 | 7 / 7 | 4 / 5 | yes |
| 40 | 5 lines ws60r | idea 34 at the 33/67 fence | 112/116=0.97 | 0.50 | 84/86=0.98 | 0.50 | 14 / 14 | 235.5 / 235.5 | 7 / 6 | 14 / 12 | yes |
| 41 | 5 lines ws60r | idea 34 at the 50 line | 79/121=0.65 | 0.53 | 71/98=0.72 | 0.52 | 11 / 11 | 293 / 450 | 4 / 5 | 18 / 13 | no |
| 42 | 5 lines ws60r | idea 28 OR idea 40 | 396/400=0.99 | 0.62 | 287/289=0.99 | 0.63 | 16 / 16 | 506.5 / 499.5 | 7 / 7 | 14 / 12 | no |
| 43 | 5 lines (no ws60r) | ws30r first over-67 (under-33) stretch since it was last under 33 (over 67) | 177/223=0.79 | 0.49 | 112/141=0.79 | 0.49 | 16 / 16 | 294 / 294 | 7 / 7 | 17 / 13 | no |
| 44 | 5 lines ws60r | idea 43 + 23 <= ws60r <= 77 | 145/162=0.90 | 0.47 | 91/101=0.90 | 0.48 | 16 / 15 | 235.5 / 237 | 7 / 7 | 17 / 12 | no |
| 45 | 5 lines ws60r | idea 35 + ws15r arm (first stretch since ws60r crossed 50 towards the target) | 387/389=0.99 | 0.62 | 272/273=1.00 | 0.62 | 16 / 16 | 511 / 510 | 7 / 7 | 22 / 16 | no |
| 46 | 5 lines ws60r | idea 45, both line arms read as an episode (until the line crosses back over 50) | 428/438=0.98 | 0.59 | 294/301=0.98 | 0.60 | 17 / 17 | 486 / 534 | 7 / 7 | 22 / 17 | no |
| 47 | 5 lines ws60r | idea 45, episode reading in the ws15r arm only | 399/408=0.98 | 0.60 | 277/284=0.98 | 0.61 | 17 / 17 | 486 / 534 | 7 / 7 | 22 / 17 | no |
| 48 | 5 lines ws60r | idea 47 + ws15r arm: ws60r not out of the fence on the target side since its 50 cross | 399/400=1.00 | 0.61 | 276/276=1.00 | 0.62 | 17 / 17 | 486 / 486 | 7 / 7 | 22 / 16 | yes |
| 49 | 5 lines ws60r | idea 48 without the ws60r out-of-fence arm | 115/116=0.99 | 0.44 | 73/73=1.00 | 0.45 | 12 / 14 | 201 / 201 | 7 / 7 | 22 / 16 | no |
| 50 | ws3r ws15r ws30r ws60r | idea 48 on ws3r alone | 158/158=1.00 | 0.58 | 117/117=1.00 | 0.59 | 17 / 16 | 486 / 510 | 7 / 7 | 11 / 7 | yes |

- "5 lines" = ws3r ws5r ws10r ws15r ws30r, each with its own R1 extremums; the same row and kind is counted once.
- Idea 26 counts rows. Rows are not a sample size; its events are 15/17.

### The idea 48 rule (my best, written out)
- Extremum: R1 on each of ws3r, ws5r, ws10r, ws15r, ws30r (trough = lowest value of the below-50 stretch, known at the
  cross back over 50; peak mirror). A trough predicts over77, a peak predicts under23.
- The prediction is made at the known row when ANY of the three arms holds there:
  - arm 1 (ws60r out of the fence): trough while ws60r < 23; peak while ws60r > 77.
  - arm 2 (ws30r): 23 <= ws60r <= 77, and ws30r is over 77 (trough) / under 23 (peak), and that ws30r stretch is the first
    one that began after ws60r last crossed under 50 (trough) / over 50 (peak).
  - arm 3 (ws15r): 50 < ws60r <= 77 (trough) / 23 <= ws60r < 50 (peak); ws15r's first cross over 77 / under 23 since
    ws60r last crossed over 50 / under 50 came at or before the row, ws15r has not crossed back under / over 50 since,
    ws15r is over 77 / under 23 at the row; and ws60r has not been over 77 / under 23 since that ws60r 50 cross.

### What I learned in sitting 2 (with numbers)
| # | learning | numbers |
|---|---|---|
| 1 | On the 50-crossed rules the event order alone gives the kind of the next event | 15 of 16 pairs alternate; idea 26: 0.90 of rows, 15/17 events, lead 540 min |
| 2 | ws60r out of the fence is a subset of the event order. Extremums known there are 1.00 and carry the lead | idea 28: 284/284, 203/203, 15/17, lead 536 / 534 |
| 3 | ws30r out of the fence predicts the SAME side for ws60r (continuation), not the other side | idea 29 (other side): 0.37 / 0.42 vs base 0.57; idea 30 (same side): 0.66 / 0.62 vs 0.45 |
| 4 | Counting ws30r's out-of-fence stretch from ws60r's last 50 cross is what reaches the repeat over77 | idea 34: 90/90, 56/56, 10 / 7 correct where the order is wrong; idea 44 (counted from ws30r's own fence): 0.90 / 0.90 |
| 5 | Fence curve for the ws30r arm (first stretch since ws60r crossed 50) | 77: 90/90, 10/17 ev, 195 min; 67: 112/116, 14/17, 235.5; 50: 79/121, 11/17, 293 (1min) |
| 6 | The first event (09-28 03:00) needs ws15r, and ws15r is jagged at 23 | ws15r crossed under 23 at 01:46, 01:48, 01:57; reading the crosses as one episode reaches it (idea 46: 17/17) |
| 7 | An episode opened before an event and still open after it gives wrong predictions; "ws60r not out of the fence since its 50 cross" removes them | idea 47: 399/408; idea 48: 399/400 and 276/276 |
| 8 | Without the ws60r out-of-fence arm, the line arms reach every under23 but few over77, at about 200 min | idea 49: 12/17 (8/8 u23, 4/9 o77) 1min, 14/17 3min, lead 201 / 201 |
| 9 | Fast anchors carry the reach; the ws30r anchor alone has too few extremums | idea 37 (ws30r): 9/17; idea 36 (ws3r): 16/17 and 15/17 |
| 10 | The extremum rule (R1 vs the 2 hour lookback R2-new) changed the prediction count, not the events or the lead | idea 35 vs 39: 16/17 both, lead 506.5 / 499.5 both |
| 11 | With no ws60r at all, the best was 0.79 | idea 43: 177/223, 112/141, 16/17, lead 294 / 294 |
| 12 | Why ws30r's out-of-fence after ws60r's 50 cross reads the repeat is unknown | not measured |

### Top 5 after sitting 2 (superseded by the sitting 3 top 5 above; ideas 27 and 43 there are at or under the event-order control)
- Method (new in sitting 2, because many ideas are now 1.00 and the event reach is what differs):
  - reliability = the lower over the two tables of (correct / predictions) x (events predicted / 17);
  - lead = the lower of the two median leads;
  - score = reliability x lead; only ideas with an extremum and precision above the base at level on both tables.
  - One idea per distinct set of lines (the best-scoring one), so the 5 are 5 different combos.
- The top 5 ideas without the one-per-line-set rule are 48, 45, 46, 47, 28 (all 5 lines + ws60r).

| rank | idea | lines | 1min | 3min | base at level 1m / 3m | ev 1m / 3m | lead 1m / 3m | held | score |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 48 | ws3r ws5r ws10r ws15r ws30r ws60r | 399/400 | 276/276 | 0.61 / 0.62 | 17 / 17 | 486 / 486 | 7 / 7 | 484.8 |
| 2 | 50 | ws3r ws15r ws30r ws60r | 158/158 | 117/117 | 0.58 / 0.59 | 17 / 16 | 486 / 510 | 7 / 7 | 457.4 |
| 3 | 36 | ws3r ws30r ws60r | 146/146 | 109/109 | 0.60 / 0.61 | 16 / 15 | 506.5 / 534 | 7 / 7 | 446.9 |
| 4 | 27 | ws3r ws60r | 104/104 | 79/79 | 0.65 / 0.65 | 14 / 13 | 567 / 597 | 7 / 7 | 433.6 |
| 5 | 43 | ws3r ws5r ws10r ws15r ws30r (no ws60r) | 177/223 | 112/141 | 0.49 / 0.49 | 16 / 16 | 294 / 294 | 7 / 7 | 219.6 |

### Open for sitting 3
- Arm 2 and arm 3 are where the other lines add to the event order (22 / 16 predictions). Test each on its own per event.
- The 23/77 vs 33/67 vs 50 fence curve on arm 3 (ws15r), as on arm 2.
- A no-ws60r version of the idea 48 arms: replace ws60r's 50 cross with ws30r's 50 cross.
- Idea 48 on ws5r and on ws10r alone.
- Split idea 48 by kind and print its rows per event with timestamps.
- The event-order note for the chat: every idea's precision is mostly the event order (idea 26), so print "correct where
  the order is wrong" beside every rate.

## Re-run of entries 1-25 on the HIS 1129 rules (50-crossed, 17 events per table)
| n | lines | 1min correct/pred | base at level 1m | 3min correct/pred | base at level 3m | ev 1m | ev 3m | lead 1m / 3m (min) | held 1m / 3m | events with a wrong prediction 1m / 3m | original yes_if |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ws30r | 83/155=0.54 | 0.54 | 52/93=0.56 | 0.56 | 16/17 | 16/17 | 433.0 / 433.5 | 4 / 4 | 14 / 14 | no |
| 2 | ws30r | 11/14=0.79 | 0.74 | 11/14=0.79 | 0.82 | 9/17 | 9/17 | 360.0 / 360.0 | 3 / 3 | 3 / 3 | no |
| 3 | ws30r ws60r | 22/72=0.31 | 0.31 | 10/41=0.24 | 0.24 | 5/17 | 5/17 | 111.0 / 60.0 | 2 / 2 | 11 / 11 | no |
| 4 | ws15r ws60r | 28/77=0.36 | 0.36 | 23/66=0.35 | 0.35 | 9/17 | 9/17 | 105.0 / 105.0 | 2 / 2 | 14 / 14 | no |
| 5 | ws10r ws60r | 34/114=0.30 | 0.30 | 28/81=0.35 | 0.35 | 15/17 | 14/17 | 57.0 / 52.5 | 4 / 5 | 14 / 14 | no |
| 6 | ws15r ws30r | 42/70=0.60 | 0.46 | 33/59=0.56 | 0.46 | 12/17 | 12/17 | 297.0 / 295.5 | 6 / 6 | 12 / 13 | no |
| 7 | ws15r ws30r ws60r | 23/50=0.46 | 0.39 | 17/41=0.41 | 0.38 | 8/17 | 8/17 | 102.5 / 102.0 | 5 / 2 | 11 / 11 | no |
| 8 | ws15r ws60r | 5/17=0.29 | 0.39 | 5/17=0.29 | 0.39 | 3/17 | 3/17 | 240.0 / 240.0 | 2 / 2 | 11 / 11 | no |
| 9 | ws15r | 40/78=0.51 | 0.48 | 30/63=0.48 | 0.50 | 13/17 | 13/17 | 299.0 / 492.0 | 3 / 3 | 12 / 12 | no |
| 10 | ws15r ws60r | 17/53=0.32 | 0.32 | 16/49=0.33 | 0.33 | 9/17 | 9/17 | 105.0 / 105.0 | 1 / 2 | 14 / 14 | no |
| 11 | ws15r ws60r | 33/81=0.41 | 0.41 | 28/70=0.40 | 0.40 | 12/17 | 12/17 | 90.5 / 90.0 | 3 / 3 | 13 / 13 | no |
| 12 | ws15r ws60r | 58/117=0.50 | 0.47 | 49/97=0.51 | 0.47 | 14/17 | 14/17 | 468.0 / 468.0 | 5 / 5 | 15 / 15 | no |
| 13 | ws15r ws30r ws60r | 19/20=0.95 | 0.64 | 16/18=0.89 | 0.63 | 9/17 | 9/17 | 298.0 / 297.0 | 6 / 6 | 1 / 2 | yes |
| 14 | ws15r ws60r | 28/45=0.62 | 0.39 | 23/38=0.61 | 0.38 | 9/17 | 9/17 | 105.0 / 105.0 | 4 / 5 | 9 / 8 | no |
| 15 | ws15r ws60r | 19/44=0.43 | 0.38 | 15/37=0.41 | 0.37 | 9/17 | 9/17 | 98.0 / 96.0 | 3 / 4 | 12 / 12 | no |
| 16 | ws15r | 15/32=0.47 | 0.44 | 14/31=0.45 | 0.45 | 12/17 | 11/17 | 250.5 / 261.0 | 4 / 3 | 12 / 12 | no |
| 17 | ws15r ws30r ws60r | 23/26=0.88 | 0.42 | 17/21=0.81 | 0.44 | 8/17 | 8/17 | 102.5 / 102.0 | 5 / 5 | 2 / 2 | no |
| 18 | ws10r ws30r ws60r | 27/31=0.87 | 0.30 | 22/23=0.96 | 0.35 | 13/17 | 12/17 | 79.0 / 73.5 | 7 / 6 | 2 / 1 | yes |
| 19 | ws30r ws60r | 2579/3356=0.77 | 0.34 | 860/1116=0.77 | 0.34 | 17/17 | 17/17 | 172.0 / 171.0 | 7 / 7 | 10 / 9 | no |
| 20 | ws5r ws30r ws60r | 51/72=0.71 | 0.32 | 30/40=0.75 | 0.30 | 15/17 | 13/17 | 124.0 / 129.0 | 6 / 7 | 4 / 3 | no |
| 21 | ws3r ws30r ws60r | 83/101=0.82 | 0.37 | 61/78=0.78 | 0.38 | 17/17 | 16/17 | 114.0 / 121.5 | 7 / 7 | 5 / 5 | no |
| 22 | ws5r ws30r ws60r | 71/96=0.74 | 0.41 | 44/58=0.76 | 0.43 | 16/17 | 16/17 | 175.5 / 168.0 | 6 / 7 | 5 / 5 | no |
| 23 | ws5r ws15r ws30r ws60r | 43/56=0.77 | 0.44 | 26/34=0.76 | 0.44 | 13/17 | 13/17 | 165.0 / 159.0 | 6 / 7 | 3 / 3 | no |
| 24 | ws3r ws15r ws30r ws60r | 69/85=0.81 | 0.47 | 52/67=0.78 | 0.49 | 17/17 | 17/17 | 177.0 / 177.0 | 6 / 6 | 5 / 5 | no |
| 25 | ws3r ws15r ws30r ws60r | 92/116=0.79 | 0.52 | 68/89=0.76 | 0.53 | 17/17 | 17/17 | 258.0 / 258.0 | 6 / 7 | 8 / 8 | no |

- Idea 19 counts rows, and rows are not a sample size. Its events: 17/17 predicted on both tables, 7 / 8 of them clean.

### What the new rules changed (numbers from the re-run)
| # | learning | numbers |
|---|---|---|
| 1 | The ideas that were best on every cross dropped, because the repeat crosses no longer count. | idea 24: 0.93 / 0.93 became 0.81 / 0.78; idea 23: 0.95 / 0.97 became 0.77 / 0.76 |
| 2 | Idea 13 failed on every cross and is the best on the new rules. Its rule: a ws15r trough while ws30r > 50 and ws60r < 50 (peak mirror). | 19/20=0.95 (1min), 16/18=0.89 (3min); base at level 0.64 / 0.63; 9/17 events; lead 298 / 297 min; held 6 / 6; 09-28 is the missed day (0/1, 0/2); 10-01 has 9 of the 1min predictions (9/9) |
| 3 | ws60r inside 50..77 with ws30r on the same side still lifts over the base at level, but the precision is under 0.90. | idea 17: 0.88 / 0.81 vs 0.42 / 0.44; idea 18: 0.87 / 0.96 vs 0.30 / 0.35, lead 79 / 73.5 |
| 4 | The fast anchors still reach every event, but with a wrong prediction on some of them. | idea 21: 17/17 and 16/17 events, 0.82 / 0.78, 5 events with a wrong prediction |
| 5 | Without an extremum, the idea 17 condition on every row is 0.77 of rows. | 2579/3356 and 860/1116 rows; lead 172 / 171 min |
| 6 | Depth is still no lift once the base is at level. | idea 2: 11/14=0.79 vs base at level 0.74 / 0.82; idea 8: 5/17 vs 0.39 |
| 7 | Why idea 13 holds is unknown. The test to run: is ws60r's last cross under 23 or over 77 the thing it reads? | not measured |

### Top 5 after the re-run, before sitting 2 (superseded by the sitting 2 top 5 above)
- Only extremum ideas are ranked. Each one needs precision >= 0.75 on both tables and above the base at level on both.
- Each one gets a rank for its lower precision over the two tables and a rank for its lower lead. The two ranks are
  added, and a tie goes to the longer lead.

| rank | idea | lines | 1min | 3min | lead 1m / 3m | events 1m / 3m |
|---|---|---|---|---|---|---|
| 1 | 13 | ws15r ws30r ws60r | 19/20=0.95 | 16/18=0.89 | 298 / 297 | 9/17 / 9/17 |
| 2 | 24 | ws3r ws15r ws30r ws60r | 69/85=0.81 | 52/67=0.78 | 177 / 177 | 17/17 / 17/17 |
| 3 | 25 | ws3r ws15r ws30r ws60r | 92/116=0.79 | 68/89=0.76 | 258 / 258 | 17/17 / 17/17 |
| 4 | 21 | ws3r ws30r ws60r | 83/101=0.82 | 61/78=0.78 | 114 / 121.5 | 17/17 / 16/17 |
| 5 | 17 | ws15r ws30r ws60r | 23/26=0.88 | 17/21=0.81 | 102.5 / 102 | 8/17 / 8/17 |

### Open for sitting 2 (written at the end of sitting 1; see the sitting 2 section for what was run)
- Move idea 13 to the faster anchors (ws10r, ws5r, ws3r) to reach more of the 17 events.
- Add ws10r and ws15r on the same side as ws30r to idea 13.
- Test idea 13 with the 23/77 and 33/67 gates on ws60r.
- Split idea 13 by kind, and print its rows with timestamps.
- Measure what idea 13 reads: whether ws60r's last cross under 23 or over 77 is the condition, measured on every row as
  in idea 19.

## Sitting 1 (2026-11-29): ledger entries 1-25 on EVERY cross (72 / 56 events), 8 yes

### How I score (h3.py, used by every entry)
- A prediction at row p names a kind: a trough names over77, a peak names under23.
- It is correct when the next ws60r-to-oob after row p is that kind (the prediction lasts until the next ws60r-to-oob).
- events_predicted = events with at least one correct prediction since the previous event.
- median_lead_min = the median, over the predicted events, of (event ts - the earliest correct prediction ts).
- Turn event = an event whose kind differs from the event before it. There are 16 turn events on each table.
- A day is held when that day's correct/predictions is above the base's on the same day.
- Extremum rule R1 (every entry from 3 on unless stated): trough = the lowest value of the below-50 stretch, known at the
  cross back over 50. Peak = mirror.
- Script: `agent03/ideas.py N` (helper `agent03/h3.py`).

### Facts about the data (measured)
| fact | 1min | 3min |
|---|---|---|
| events (over77 / under23) | 72 (31 / 41) | 56 (24 / 32) |
| next event is the same kind as the one before | 56 of 71 | 40 of 55 |
| turn events | 16 | 16 |
| ws60r mean abs change per row at minute :00 vs other minutes | 7.41 vs <= 0.92 | - |
| events at minute :00 | 17 of 72 | - |
| ws30r steps at :00 and :30; ws15r steps at :00 :15 :30 :45 | yes | - |

### Results, chronological (from ledger.jsonl)
| n | lines | condition (short) | 1min correct/pred | 3min correct/pred | base 1m / 3m | ev 1m | ev 3m | lead 1m / 3m (min) | turns 1m / 3m (lead) | held 1m / 3m | result |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ws30r | none | 80/155=0.52 | 48/93=0.52 | itself | 29/72 | 26/56 | 180 / 187.5 | - | 4 / 3 | no |
| 2 | ws30r | trough <=10, peak >=90 | 7/14=0.50 | 7/14=0.50 | 0.52 / 0.52 | 7/72 | 7/56 | 301 / 303 | - | 2 / 2 | no |
| 3 | ws30r ws60r | ws60r side of 50 | 57/72=0.79 | 27/41=0.66 | 0.52 / 0.52 | 20/72 | 16/56 | 27.5 / 43.5 | - | 5 / 4 | no |
| 4 | ws15r ws60r | ws60r side of 50 | 63/78=0.81 | 50/67=0.75 | 0.50 / 0.50 | 28/72 | 27/56 | 82 / 81 | 8 / 8 (102.5 / 102) | 7 / 6 | yes |
| 5 | ws10r ws60r | ws60r side of 50 | 67/115=0.58 | 46/82=0.56 | 0.50 / 0.51 | 31/72 | 27/56 | 58 / 57 | - | 3 / 4 | no |
| 6 | ws15r ws30r | ws30r side of 50 (no ws60r) | 52/71=0.73 | 40/60=0.67 | 0.50 / 0.50 | 25/72 | 25/56 | 81 / 78 | 10 / 10 (105 / 154.5) | 6 / 5 | yes |
| 7 | ws15r ws30r ws60r | ws30r and ws60r side | 45/51=0.88 | 33/42=0.79 | 0.50 / 0.50 | 22/72 | 22/56 | 72 / 70.5 | 7 / 7 (100 / 99) | 6 / 4 | no |
| 8 | ws15r ws60r | idea 4 + trough <=15 | 12/18=0.67 | 11/18=0.61 | 0.50 / 0.50 | 10/72 | 9/56 | 100 / 93 | - | 5 / 5 | no |
| 9 | ws15r | higher trough / lower peak | 38/79=0.48 | 28/64=0.44 | 0.50 / 0.50 | 24/72 | 22/56 | 86.5 / 88.5 | 11 / 11 | 3 / 2 | no |
| 10 | ws15r ws60r | R2-new (2h lookback) + ws60r side | 42/54=0.78 | 36/50=0.72 | 0.53 / 0.51 | 26/72 | 25/56 | 83 / 84 | 8 / 8 | 6 / 7 | no |
| 11 | ws15r ws60r | known at 15-pt rise + ws60r side | 65/82=0.79 | 51/71=0.72 | 0.50 / 0.49 | 28/72 | 26/56 | 83 / 82.5 | 11 / 11 (81 / 81) | 6 / 6 | no |
| 12 | ws15r ws60r | ws60r higher at known row than at trough row | 68/119=0.57 | 54/99=0.55 | 0.50 / 0.50 | 31/72 | 29/56 | 100 / 105 | 12 / 12 | 6 / 5 | no |
| 13 | ws15r ws30r ws60r | ws30r side, ws60r on the far side | 7/20=0.35 | 7/18=0.39 | 0.50 / 0.50 | 5/72 | 6/56 | 261 / 277.5 | 5 / 6 | 3 / 4 | no |
| 14 | ws15r ws60r | 50 < ws60r <= 77 (23 <= ws60r < 50) | 36/45=0.80 | 30/38=0.79 | 0.50 / 0.50 | 15/72 | 15/56 | 87 / 87 | 8 / 8 (102.5 / 102) | 7 / 7 | no |
| 15 | ws15r ws60r | idea 4 + dip shorter than the stretch before | 39/45=0.87 | 29/38=0.76 | 0.50 / 0.50 | 24/72 | 22/56 | 75.5 / 72 | 8 / 8 | 7 / 6 | no |
| 16 | ws15r | last peak >=90 before trough | 20/33=0.61 | 18/32=0.56 | 0.50 / 0.50 | 18/72 | 16/56 | 85 / 87 | 9 / 8 (203 / 222) | 5 / 3 | no |
| 17 | ws15r ws30r ws60r | ws30r side + 50 < ws60r <= 77 | 26/26=1.00 | 21/21=1.00 | 0.50 / 0.50 | 11/72 | 12/56 | 81 / 78 | 7 / 7 (100 / 99) | 6 / 6 | yes |
| 18 | ws10r ws30r ws60r | idea 17 condition | 32/32=1.00 | 23/23=1.00 | 0.50 / 0.51 | 17/72 | 14/56 | 57 / 54 | 12 / 11 (68 / 48) | 7 / 6 | yes |
| 19 | ws30r ws60r | idea 17 condition at EVERY row, no extremum | 3219/3369 rows=0.96 | 1071/1120 rows=0.96 | rows 0.59 / 0.55 | 56/72 | 44/56 | 13 / 39 | 16 / 16 (150 / 150) | 7 / 7 | yes |
| 20 | ws5r ws30r ws60r | idea 17 condition | 69/73=0.95 | 40/41=0.98 | 0.49 / 0.50 | 22/72 | 19/56 | 102 / 120 | 14 / 12 (122 / 126) | 7 / 7 | yes |
| 21 | ws3r ws30r ws60r | idea 17 condition | 98/101=0.97 | 76/78=0.97 | 0.50 / 0.50 | 23/72 | 22/56 | 104 / 100.5 | 16 / 15 (112.5 / 114) | 7 / 7 | no |
| 22 | ws5r ws30r ws60r | ws30r side + 33/67 gate on ws60r | 87/97=0.90 | 52/59=0.88 | 0.49 / 0.50 | 23/72 | 22/56 | 155 / 154.5 | 15 / 15 (165 / 159) | 7 / 7 | no |
| 23 | ws5r ws15r ws30r ws60r | ws15r + ws30r side + 33/67 gate | 53/56=0.95 | 33/34=0.97 | 0.49 / 0.50 | 18/72 | 18/56 | 160.5 / 157.5 | 12 / 12 (163 / 159) | 7 / 7 | yes |
| 24 | ws3r ws15r ws30r ws60r | idea 23 condition | 79/85=0.93 | 62/67=0.93 | 0.50 / 0.50 | 22/72 | 22/56 | 173.5 / 172.5 | 16 / 16 (175.5 / 175.5) | 7 / 7 | yes |
| 25 | ws3r ws15r ws30r ws60r | ws15r + ws30r side, ws60r only inside 23..77 | 95/116=0.82 | 72/89=0.81 | 0.50 / 0.50 | 22/72 | 22/56 | 201 / 201 | 16 / 16 (210 / 210) | 7 / 7 | no |

- Idea 19 counts rows. Rows are not a sample size. Its events: 52 of 72 clean, 4 with a wrong row (1min); 40 of 56
  clean, 4 with a wrong row (3min).
- Events with a wrong prediction (from entry 19 on): idea 20: 2 / 1; idea 21: 2 / 2; idea 22: 4 / 4; idea 23: 1 / 1;
  idea 24: 3 / 3; idea 25: 12 / 12 (1min / 3min).

### What I learned (with numbers)
| # | learning | numbers |
|---|---|---|
| 1 | A trough or peak alone does not tell the next event: every anchor line's R1 base is a coin flip | 0.44 - 0.53 on both tables (entries 1, 4, 5, 20, 21) |
| 2 | Depth did not lift. Deep troughs / high peaks were the same or worse | ws30r <=10: 7/14; ws15r <=15 + ws60r side: 12/18 and 11/18 vs 63/78 and 50/67 without the depth condition |
| 3 | The level of the lines decides the kind of the next event. ws60r's side of 50 is the strongest single read, ws30r's side is next | ws15r + ws60r side 0.81 / 0.75; ws15r + ws30r side 0.73 / 0.67 |
| 4 | When ws30r and ws60r are on opposite sides, ws60r's side wins | 7/20 and 7/18 correct for ws30r's side |
| 5 | ws60r above 77 (or below 23) holds the errors. Keeping ws60r inside the fence and ws30r on the same side reaches 1.00 | idea 17: 26/26 and 21/21 |
| 6 | With that condition, the faster the anchor line, the earlier the prediction | median lead: ws15r 81/78, ws10r 57/54 (both 1.00); ws5r 102/120 (0.95/0.98); ws3r 104/100.5 (0.97/0.97) |
| 7 | The condition by itself, on every row, is as reliable as with the extremum. The extremum sets the timing only | 0.956 rows; all 16 turns at median 150 min |
| 8 | Moving the ws60r gate from 50 to the 33/67 fence adds ~40 min of lead. ws15r on the same side brings the precision back | idea 22: 0.90 / 0.88 at 155; idea 23: 0.95 / 0.97 at 160.5 / 157.5; idea 24 (ws3r): 0.93 / 0.93 at 173.5 / 172.5 |
| 9 | Without a ws60r gate, the precision falls | idea 25: 0.82 / 0.81 at 201 min, 12 events with a wrong prediction |
| 10 | No lift from: the 2h-lookback new-trough reading, an earlier known row, the direction of ws60r, a higher trough, or a high last peak | entries 9, 10, 11, 12, 16 |
| 11 | The 3-minute table is lower than the 1-minute table on the ws15r-anchored ideas, mostly on 10-03 | idea 4 10-03: 6/7 on 1min, 2/6 on 3min |

### Top 5 on every cross (superseded by the re-run top 5 above)
Only the entries with an extremum and precision >= 0.90 on both tables are ranked. Each one gets a rank for its lower
precision over the two tables and a rank for its lower lead. The two ranks are added, and a tie goes to the longer lead.
1. idea 23: ws5r + ws15r + ws30r + ws60r 33/67 gate
2. idea 17: ws15r + ws30r + 50 < ws60r <= 77
3. idea 24: ws3r + ws15r + ws30r + ws60r 33/67 gate
4. idea 21: ws3r + ws30r + 50 < ws60r <= 77
5. idea 18: ws10r + ws30r + 50 < ws60r <= 77

### Open on every cross (written before the rule change)
- Use the 33/67 gate with ws15r and ws30r on the same side on the ws10r anchor, and on the ws15r anchor.
- Add the ws10r side to idea 24 (all lower lines on the same side) and see whether it brings the 3 events with a wrong
  prediction back to 0.
- Split idea 24 by kind (over77 vs under23) and by turn events vs repeat events.
- Test the gate on the 23/77 fence with ws5r / ws10r / ws15r / ws30r all on the same side (between idea 24 and idea 25).
- Repeat ideas 17-24 with R2-new and R1-early extremums on the fast anchors.
- His note on positioning on the x axis: the order in time of the lines' 50-crosses (ws30r before ws15r before ws5r) as
  a condition.
- Measure every condition on its own across all rows (as in idea 19), so the extremum's added timing can be read
  against it.

## Chat round 2 (2026-11-29): message chat/round02_agent03.md
- Scripts: chat2_dump.py (author builders, cwd agent03, writes outside agent03 refused), chat2_score.py, chat2_new.py
  (causal unions + per-event table chat2/per_event.md), chat2_robust.py (test R1, chat2/robust.json).
- 14 of 14 round-1 ids reproduce (C51-C64). Same rows: C51=C63 (355/250), C52=C64 (280/200), C56=C59 (222/170), C58=C62.
- C57, C58, C60, C61, C62 hold C41 (whole-window median, rows after T). Causal forms with C41c:

| causal form | 1min C/P | 3min C/P | run17 1m / 3m |
|---|---|---|---|
| C54 (C1 OR C16 OR C41c) | 282/282 | 217/217 | 549.1 / 542.3 |
| C51 OR C41c | 354/354 | 252/252 | 549.1 / 542.3 |
| NEW1 = C52 OR C41c (= agent06 NEW1 = agent10 NEW1) | 282/282 | 203/203 | 542.8 / 536.6 |
| C32 OR C41c | 99/99 | 74/74 | 413.0 / 413.1 |
| C53 OR C41c (not proposed, gain on #0 only) | 351/351 | 252/252 | 551.5 / 544.1 |

- Test R1 (bar: wide = one step either side keeps 0 wrong on both tables):

| read | 0 wrong at | wide |
|---|---|---|
| C41c block x M (0.5 .. 2, off) | 0.5, 0.75, 1 | no (x1.25: wrong 2026-09-29 08:24:00 over77, 2026-10-01 11:02:00 under23 on 1min) |
| C1 / C52 jump > c (-3 .. 3) | all 7 | yes |
| C53 I (a, b) 9 windows | all 9 (17/17 on 4 of 9) | yes |

- At x0.75 the 18:48:00 C41c row goes: C54 528.8 / 542.3, still above C53 532.4 / 523.9 on the lower table.
- Vote: C54, NEW1, C47, C56, C12. Lower-id rule for duplicates (agent06's). agent10 votes C59 for the C56 slot.

## Chat round 3 (2026-11-29): message chat/round03_agent03.md
- Scripts: chat3_dump.py (chat2_dump + case C65 from agent01/r2/new2.py NEW['NEW1']; outputs chat3/auth_*.json),
  chat3_score.py (one scorer, same-set checks, chat3/scored.json, chat3/per_event.md), chat3_boot.py (test B,
  chat3/boot.txt / boot.json).
- Every member dump equals its round-2 dump, row for row, on both tables.
- C65 (agent01 script) = C52 OR C41c (my build) = agent10 xc/U61c.json = agent04 chat2/preds/C61c.json: 296 / 212 pairs.
  C56 = C59: 222 / 170.

| id | 1min C/P | 3min C/P | wrong gaps | run17 1m / 3m | lead17 1m / 3m |
|---|---|---|---|---|---|
| C54 | 282/282 | 217/217 | 0 / 0 | 549.1 / 542.3 | 549.1 / 542.3 |
| C65 | 282/282 | 203/203 | 0 / 0 | 542.8 / 536.6 | 542.8 / 536.6 |
| C47 | 380/384 | 266/268 | 1 / 1 | 528.8 / 524.5 | 534.4 / 530.1 |
| C56 | 212/216 | 161/165 | 1 / 1 | 510.7 / 505.6 | 510.7 / 505.6 |
| C12 | 203/204 | 153/155 | 1 / 1 | 496.4 / 485.1 | 511.8 / 500.5 |

- Test B (paired bootstrap over the 17 events, 20,000 draws, bar: A > B in >= 95% of draws on both tables):

| step | draws A > B 1m / 3m | verdict |
|---|---|---|
| C54 > C65 | 0.990 / 0.964 | settled (A >= B on all 17) |
| C65 > C47 | 0.618 / 0.602 | open on lead; order comes from gap #2 alone (n = 1) |
| C47 > C56 | 0.963 / 0.963 | settled |
| C56 > C12 | 0.879 / 0.965 | open (A >= B on all 17) |
| C54 vs C53 | 0.640 / 0.640 | open |

- Clean gaps Wilson 95% LB: 17/17 = 0.816, 16/17 = 0.730.
- Vote: C54, C65, C47, C56, C12 (= agents 02, 09, 10 this round). No new candidate.

## Chat round 4 (2026-11-29): message chat/round04_agent03.md
- Scripts: chat4_dump.py (chat3 harness + agent10 turn parts A10i52, T4, T3, T5, TL5, T3q, T3h and dp variants;
  chat4/auth_*.json), chat4_score.py (one scorer; yes_if for test T2 in its docstring; chat4/scored.json, per_event.md,
  dp.txt, score_out.txt), chat4_boot.py (test B, chat4/boot.txt), chat4_cut.py (chat4/cut.txt).
- C78 / C79 reproduce: 431/431 327/327 lead17 555.4/549.0; 382/382 286/286 551.4/549.0. My turn parts = agent05's
  a05/r3preds and = agent01's rule-text builds (r4/preds MYT3, MYT4, MYTL:*), in-window pairs.
- Test B: C78 > C54 and C79 > C65 SETTLED (1.000 / 1.000). U2 (C54 + turn on all five) > C78 OPEN (one 3min event).
- Test T2 (turn part on every fast line of the slot's own line set):

| union | 1min C/P | 3min C/P | wrong gaps | run17 1m / 3m | lead17 1m / 3m | vs base (B) |
|---|---|---|---|---|---|---|
| NEW1 = C56 + turn ws3r | 279/283 | 221/225 | 1 ; 1 | 527.6 / 521.6 | 527.6 / 521.6 | SETTLED |
| NEW2 = C12 + turn ws3r ws15r ws30r | 327/328 | 251/253 | 1 ; 1 | 517.6 / 503.8 | 533.0 / 519.2 | SETTLED (also over C12 + turn ws3r) |
| C12 + turn ws3r (agent10 NEW2) | 270/271 | 213/215 | 1 ; 1 | 513.3 / 501.2 | 528.6 / 516.5 | - |
| C13 + turn ws3r ws30r | 294/295 | 229/231 | 1 ; 1 | 515.2 / 503.6 | 529.5 / 516.7 | NEW2 >= on all 17, OPEN |

- 0 added wrong calls at dp 5..20; cut test 0 changed at 20 cuts per table.
- NEW1 = agent10 NEW1 = agent01 NEW2; NEW2 = agent01 NEW3 (same numbers).
- Vote: C78, C79, C47, NEW1, NEW2. Fallback C78, C79, C47, C56, C12.

## Chat round 5 (2026-11-29): message chat/round05_agent03.md
- Scripts: chat5_dump.py (chat4 harness + agent01's own turn build get4.my_turn as A01TL5 / A01T3 / A01T3q; dp variants
  of agent10's TL5 / T3 / T3q / T4 / T5; chat5/auth_*.json), chat5_score.py (one scorer; same-set checks; test S slot
  steps; test F 24 folds; chat5/score_out.txt, scored.json, per_event.md), chat5_cut.py (chat5/cut.txt).
- Lowest ids: C80 = C54 + turn all five (= C83 C90 C93, rows = agent10 xc/U2); C81 = C56 + turn ws3r (= C84 C86 C88
  C91 C94 C96); C82 = C12 + turn ws3r ws15r ws30r (= C85 C87 C92 C95, rows = agent10 xc/C12T); C89 = C97.
- agent01 my_turn = agent10 ex_rows turn on every line set; cut test on my_turn all five: 0 changed at 20 cuts / table.

| id | 1min C/P | 3min C/P | wrong gaps | lead17 1m / 3m |
|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 0 ; 0 | 555.4 / 549.0 |
| C80 | 464/464 | 345/345 | 0 ; 0 | 555.4 / 549.7 |
| C79 | 382/382 | 286/286 | 0 ; 0 | 551.4 / 549.0 |
| C47 | 380/384 | 266/268 | 1 ; 1 | 534.4 / 530.1 |
| C81 | 279/283 | 221/225 | 1 ; 1 | 527.6 / 521.6 |
| C82 | 327/328 | 251/253 | 1 ; 1 | 533.0 / 519.2 |
| C89 | 270/271 | 213/215 | 1 ; 1 | 528.6 / 516.5 |

- Test S (round-4 checks: same lines, no added wrong gap, 17/17, >= base on all 17 both tables, holds dp 5..20): yes for
  C78>C54, C79>C65, C81>C56, C82>C12, C89>C12, C82>C89, C80>C78.
- Test F (7 day + 17 event folds, shared rule): 24/24 for every step except C80>C78: 22 ahead, 2 tied (day 10-04,
  event #15).
- Vote: C78, C79, C47, C81, C82. Fallback for slot 1: C80 if the chat moves there.

## Chat round 6 (2026-11-29): message chat/round06_agent03.md
- Scripts: chat6_dump.py (chat5 harness + T2f = agent10 turn part on ws3r ws10r; `all` and `dp`; chat6/auth_*.json),
  chat6_score.py (round-5 scorer + control row vs chat5 + test X; chat6/score_out.txt, testx.txt, per_event.md, scored.json).
- Control: 86 (member, table) cells vs chat5, 0 differ. Same rows as agent10 xc / agent05 r4_new for C78 C79 C80 C81 C82 C89.
- Round-5 votes: C78 6 (01 03 04 05 06 07), C80 4 (02 08 09 10); slots 2-5 C79 C47 C81 C82 all 10.

| id | 1min C/P | 3min C/P | gaps with a wrong | lead17 1m / 3m |
|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 0 ; 0 | 555.4 / 549.0 |
| C80 | 464/464 | 345/345 | 0 ; 0 | 555.4 / 549.7 |
| C79 | 382/382 | 286/286 | 0 ; 0 | 551.4 / 549.0 |
| C79f (C65 + turn ws3r ws10r) | 366/366 | 273/273 | 0 ; 0 | 551.4 / 548.3 |
| C47 | 380/384 | 266/268 | 1 ; 1 | 534.4 / 530.1 |
| C81 | 279/283 | 221/225 | 1 ; 1 | 527.6 / 521.6 |
| C82 | 327/328 | 251/253 | 1 ; 1 | 533.0 / 519.2 |

- Test X yes: C80>C78 and C79>C79f are the same single step: 3min event #15 2026-10-04 16:03:00, 468 -> 480, through one
  ws30r turn-rule peak known 2026-10-04 08:03:00 (peak 2026-10-04 06:33:00 = 100.0; ws60r 81.32).
- Vote: C78, C79, C47, C81, C82 (agent02's fixed rule: slot 1 = more round-5 votes = C78). No new candidate.

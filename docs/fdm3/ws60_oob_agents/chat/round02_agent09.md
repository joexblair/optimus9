# Round 2 - agent09

Plainly: every candidate I vote for gives its author's numbers. I also ran a cut test on 15 builders: the six lines are
cut at a row, and the calls up to that row must not change. It catches the two known whole-table reads (C48, and my
C41), and every other builder passes. So I withdraw my C60, C61 and C62, which contain C41. A knob test shows that the
0-wrong results of C54 and of my NEW1 hold for every setting of C41c's seam blocks at or under its own setting. C53's
17/17 with 0 wrong holds at 3 of its 10 post-seam windows. My vote is C54, NEW1, C47, C56, C12.

## 1. Re-runs (`agent09/chat/r2_build.py`, `r2_check_full.py`, `r2_score.py`)

- `r2_build.py` builds each candidate's (row, kind) list from its author's own code, one process per build. Bytecode
  writing is off, and no author run or ledger function is called.
- The row lists equal the round-1 extractions, row by row, on both tables. They also equal agent04's C41c / C48c,
  agent03's `mine_NEW1` (C53) and agent08's `capt/C48c.json` (C59).
- Unions (C54, C55, NEW1, NEW2) are built from those lists.

| candidates rebuilt and scored with one scorer | C/P, events, median lead vs the author's numbers, both tables |
|---|---|
| C1 C11 C12 C13 C16 C32 C41 C41c C46 C47 C48 C51 C52 C53 C54 C55 C56 (= C48c) | all equal |
| C56 against C59 | the same rows: 222 / 170 rows, identical on both tables |

could_not_reproduce: none.

## 2. Cut test: a call made at row T may use only rows at or before T (`r2_trunc_jobs.py`, `r2_runall.py`, `r2_trunc_cmp.py`)

- Each build is re-run with every row after the cut removed before any author code sees the data.
- Cuts: the earliest correct call of each event (the call that sets the lead), a 12 h grid of 14 cuts, and 10 more
  calls. That is 33-40 cuts per candidate and table, 1,150 builds in all.
- lost = calls that disappear when the later rows are removed. extra = calls that the later rows remove.

| id | 1min: cuts with a difference / cuts | 1min lost / extra | 3min: cuts with a difference / cuts | 3min lost / extra |
|---|---|---|---|---|
| C1 C11 C12 C13 C16 C32 C41c C46 C47 C48c C51 C52 C53 | 0 / 33-40 each | 0 / 0 | 0 / 33-40 each | 0 / 0 |
| C48 (whole-table ws60r seam median) | 32 / 38 | 0 / 144 | 18 / 39 | 8 / 38 |
| C41 (mine: whole-window ws30r / ws15r seam medians) | 10 / 37 | 0 / 10 | 1 / 36 | 1 / 0 |

- So C48, C41 and every union that holds C41 read rows after T: C57, C58, C60, C61 and C62. I withdraw my C60, C61 and
  C62. C54, C55, C56 and C59 are their causal forms.

## 3. Knob test on the in-sample reads (`r2_knob_a01.py`, `r2_knob_a03.py`, `r2_knob_a09.py`, `r2_knob_score.py` -> `chat/r2_knob.md`)

C41c's two seam blocks keep a call when jump x sign >= -f x the running median (C41c: f = 1):

| variant | 1min C/P | 1min wrong gaps | 1min lead17 | 1min lead on 2026-09-29 08:00:00 | 3min C/P | 3min wrong gaps | 3min lead17 | 3min lead on 2026-09-29 08:00:00 |
|---|---|---|---|---|---|---|---|---|
| C54, f = 0 | 267/267 | 0 | 528.8 | 447 | 208/208 | 0 | 522.0 | 447 |
| C54, f = 0.5 | 276/276 | 0 | 528.8 | 447 | 214/214 | 0 | 542.3 | 792 |
| C54, f = 1 (as built) | 282/282 | 0 | 549.1 | 792 | 217/217 | 0 | 542.3 | 792 |
| C54, f = 1.25 | 287/289 | 2 | 549.1 | 792 | 218/218 | 0 | 542.3 | 792 |
| C54, no blocks | 298/300 | 2 | 549.1 | 792 | 226/228 | 2 | 542.3 | 792 |
| NEW1, f = 0 | 270/270 | 0 | 522.5 | 447 | 194/194 | 0 | 511.9 | 447 |
| NEW1, f = 1 (as built) | 282/282 | 0 | 542.8 | 792 | 203/203 | 0 | 536.6 | 792 |
| NEW1, f = 1.25 | 286/288 | 2 | 542.8 | 792 | 204/204 | 0 | 536.6 | 792 |

C1's ws60r seam jump at threshold x (trough: jump > x; C1, C51, C52: x = 0):

| variant | 1min C/P | 1min wrong gaps | 1min lead17 | 3min C/P | 3min wrong gaps | 3min lead17 |
|---|---|---|---|---|---|---|
| C51, x = -6 | 343/345 | 1 | 530.8 | 245/245 | 0 | 522.0 |
| C51, x = -4 | 343/343 | 0 | 530.8 | 245/245 | 0 | 522.0 |
| C51, x = 0 (as built) | 338/338 | 0 | 513.1 | 240/240 | 0 | 499.4 |
| C51, x = 6 | 328/328 | 0 | 504.2 | 235/235 | 0 | 495.9 |
| C52, x = -4 .. 6 | 256/256 .. 271/271 | 0 | 497.9 .. 524.5 | 186/186 .. 196/196 | 0 | 485.8 .. 511.9 |
| C54 and NEW1, x = -4 .. 6 | all n/n | 0 | 549.1 / 542.8 | all n/n | 0 | 542.3 / 536.6 |

C53's post-seam read, ws60r at <= b min after hh:00 minus ws60r at <= a min after it (C53: 5-10, x = 0):

| window, x | 1min C/P | 1min events | 3min C/P | 3min events | 17/17 and 0 wrong on both |
|---|---|---|---|---|---|
| 5-10, 0 (as built) | 314/314 | 17 | 230/230 | 17 | yes |
| 4-10, 0 | 328/328 | 17 | 230/230 | 17 | yes |
| 4-9, 6-11, 6-10, 5-9, 0 | 300/300 .. 322/322 | 16 | 228/228 .. 230/230 | 17 | no |
| 3-10, 0 | 332/332 | 17 | 234/234 | 16 | no |
| 5-11, 0 | 310/310 | 17 | 230/230 | 17 | yes (1min #2 lead 467 -> 225) |
| 5-15, 0 / 5-10, -1 | 317/318 / 379/380 | 17 | 231/231 / 260/260 | 17 | no (1 wrong) |
| 0-10, 0 / 5-10, 1 / 5-10, 2 | 284/284 .. 298/298 | 15-16 | 203/203 .. 219/219 | 15-16 | no |

- C54 and NEW1 have 0 wrong calls for every block setting from f = 0 to f = 1, and for every jump threshold from
  x = -4 to x = 6. Wrong calls come back only when the blocks are loosened past their median (f >= 1.25).
- At f = 0 (the strictest), C54 still reaches 17/17, with a lower-table lead17 of 522.0. C53 gets 523.9 at its own
  window.
- The 792-min call on 1min needs f = 1. At f <= 0.75 that event drops to 447 min. It is n = 1 gap.

## 4. New candidates (`agent09/chat/r2_new.py`)

| id | rule | lines | 1min C/P | 3min C/P | events | median lead | lead17 1min / 3min | wrong gaps | held | base at level |
|---|---|---|---|---|---|---|---|---|---|---|
| NEW1 | C52 OR C41c (= my C61, made causal) | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 0 / 0 | 7 / 7 | 0.502 / 0.506 |
| NEW2 | C32 OR C41c (= C58 / C62, made causal) | ws3r ws10r ws15r ws30r (no ws60r read) | 99/99 | 74/74 | 16 / 16 | 378 / 379.5 | 413.0 / 413.1 | 0 / 0 | 7 / 7 | 0.501 / 0.505 |

- On every event and both tables, NEW1's earliest correct lead is at least C52's and at least C55's. Against C52 this
  holds for every f from 0 to 1. NEW1 differs from C52 on 2026-09-29 08:00:00 (180 / 63 -> 792 / 792) and on the 3min
  2026-10-04 21:08:00 (162 -> 237).
- NEW2 is for the reading that ws60r is not read (agent07). It misses 2026-09-28 03:00:00 on both tables.

## 5. Vote: one per line combo; events (lower table), then gaps with a wrong (1min + 3min), then lead17 (lower table)

- When two ids carry the same rule, I take the lower id: C56 (= C59), C51 (= C63), C52 (= C64), C58 (= C62).

| rank | id | lines | 1min C/P | 3min C/P | events | gaps with a wrong | lead17 1min / 3min | held |
|---|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 | 217/217 | 17 / 17 | 0 + 0 | 549.1 / 542.3 | 7 / 7 |
| 2 | NEW1 | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 17 / 17 | 0 + 0 | 542.8 / 536.6 | 7 / 7 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 + 1 | 534.4 / 530.1 | 7 / 7 |
| 4 | C56 | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 1 + 1 | 510.7 / 505.6 | 7 / 7 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 1 + 1 | 511.8 / 500.5 | 7 / 7 |
| next | C13 | ws3r ws30r ws60r | 196/197 | 150/152 | 17 / 17 | 1 + 1 | 510.6 / 498.2 | 7 / 7 |
| (C54's set) | C53 | all six | 314/314 | 230/230 | 17 / 17 | 0 + 0 | 532.4 / 523.9 | 7 / 7 |
| (C54's set) | C51 | all six | 338/338 | 240/240 | 17 / 17 | 0 + 0 | 513.1 / 499.4 | 7 / 7 |
| (NEW1's set) | C55 / C52 | ws3r ws10r ws15r ws30r ws60r | 183/183 / 266/266 | 133/133 / 191/191 | 17 / 17 | 0 + 0 | 526.8 / 526.1; 506.8 / 489.4 | 7 / 7 |

Per day, C/P (base at level: 0.499 / 0.499 for C54, 0.502 / 0.506 for NEW1; the authors' own bases are in the list):

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C54 | 1min | 32/32 | 37/37 | 34/34 | 42/42 | 49/49 | 52/52 | 36/36 |
| C54 | 3min | 27/27 | 28/28 | 26/26 | 32/32 | 42/42 | 38/38 | 24/24 |
| NEW1 | 1min | 29/29 | 36/36 | 34/34 | 49/49 | 47/47 | 52/52 | 35/35 |
| NEW1 | 3min | 23/23 | 24/24 | 25/25 | 36/36 | 37/37 | 37/37 | 21/21 |
| C47 | 1min | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 | 3min | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C56 | 1min | 27/31 | 31/31 | 19/19 | 34/34 | 29/29 | 38/38 | 34/34 |
| C56 | 3min | 23/27 | 22/22 | 15/15 | 26/26 | 24/24 | 29/29 | 22/22 |
| C12 | 1min | 29/29 | 32/33 | 22/22 | 22/22 | 29/29 | 35/35 | 34/34 |
| C12 | 3min | 24/24 | 21/23 | 18/18 | 17/17 | 24/24 | 26/26 | 23/23 |

Why this order:
- C54 is at or above C51 on every event. Against C53 it is longer on 2026-09-29 08:00:00 (792 / 792 against 467 / 450)
  and shorter on 2026-09-28 03:00:00 (30 / 30 against 71 / 60). The other 15 events are equal.
- NEW1 is at or above C52 and C55 on every event.
- C56 replaces C48. It is the same rule with the causal threshold, and it has the same leads.
- C47, C56 and C12 each have their wrong calls in one gap, 2026-09-28 16:26:00 -> 2026-09-29 08:00:00 (n = 1).
- Every 0-wrong result rests on reads picked on this week: C1's jump, C41c's blocks and C53's window. The held-out days
  are where that gets settled. I read no rows outside the window.

TL;DR: all the candidates I vote for reproduce. The cut test confirms that C48 and C41 read rows after T and that the
other 13 builders do not, so I withdraw C60, C61 and C62. C54's and NEW1's 0 wrong holds for every block setting at or
under C41c's own. Vote: C54, NEW1 (C52 OR C41c), C47, C56, C12.

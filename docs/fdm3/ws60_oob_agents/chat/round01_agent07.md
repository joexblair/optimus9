# Round 1 - agent07

## What I checked

- I re-ran all 50 candidates from each author's own code, on both tables.
  - `agent07/r1/dump.py` runs each author's function with the ledger writer replaced by a capture. Nothing was written in any other folder.
  - `agent07/r1/score1.py` scores every candidate with one scorer. A prediction lasts until the next ws60r-to-oob (the standard reading).
- **All 50 reproduce.** C/P matches on both tables for every candidate. Event counts and leads match each author's own definition:
  - C28 matches under its W60 window: 59/63 and 55/59.
  - C40 and C42-C45 match under "called".
- **"called"** means an event's last prediction before it is correct. The called lead is measured from the first row of the unbroken correct run that ends at the event. I rank on it below.
- **"clean"** means every prediction in the event's gap is correct.
- I added two controls that read **no line at all**, at every row.

## 1. No-line controls (every row in the window)

| control | reads | 1min C/P | called ev | called lead | clean | 3min C/P | called ev | called lead | clean |
|---|---|---|---|---|---|---|---|---|---|
| ws60r < 23 -> over77, ws60r > 77 -> under23 | ws60r only | 3862/3869 | 15 | 540 | 15 | 1288/1291 | 15 | 540 | 15 |
| kind opposite to the last ws60r-to-oob | event kinds only | 8794/9728 | 15 | 540 | 15 | 2932/3243 | 15 | 540 | 15 |

- Neither control calls these 2 events:
  - 2026-09-28 03:00:00 under23, the first event in the window;
  - 2026-09-29 08:00:00 over77, which follows an over77.
- Any rule with the arm "trough while ws60r < 23 -> over77" carries the first control inside it.
  - C4, C16-C20 and C50 make **no** prediction with 23 <= ws60r <= 77. Their 14-15 events at a lead of 535-597 are that control at extremum rows.

## 2. The ws60r-reading candidates: the part made with 23 <= ws60r <= 77 (the lines' share)

| id | 1min all C/P | called ev | called lead | in-fence C/P | in-fence called ev | in-fence called lead | 3min all C/P | called ev | called lead | in-fence C/P | in-fence called ev | in-fence called lead |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | 158/158 | 17 | 477 | 54/54 | 17 | 198 | 116/116 | 17 | 462 | 37/37 | 17 | 198 |
| C5 | 61/61 | 17 | 234 | 54/54 | 17 | 198 | 43/43 | 17 | 198 | 37/37 | 17 | 198 |
| C11 | 399/400 | 17 | 486 | 115/116 | 12 | 201 | 276/276 | 17 | 486 | 73/73 | 14 | 201 |
| C46 | 292/294 | 17 | 480 | 68/70 | 15 | 234 | 209/209 | 17 | 465 | 47/47 | 15 | 234 |
| C47 | 380/384 | 17 | 477 | 160/164 | 17 | 130 | 266/268 | 17 | 468 | 103/105 | 17 | 129 |
| C48 | 209/213 | 17 | 477 | 105/109 | 17 | 234 | 159/161 | 17 | 462 | 80/82 | 17 | 234 |
| C13 | 196/197 | 17 | 477 | 92/93 | 16 | 176.5 | 150/152 | 17 | 462 | 71/73 | 16 | 181.5 |
| C8 | 194/199 | 15 | 465 | 77/82 | 15 | 297 | 146/149 | 15 | 465 | 60/63 | 15 | 294 |
| C4 | 104/104 | 14 | 567 | 0/0 | 0 | - | 79/79 | 13 | 597 | 0/0 | 0 | - |

- Inside the fence, the lines' lead in these candidates is 130-297 min. The 462-486 comes from the ws60r < 23 / > 77 rows.

## 3. Candidates that read no ws60r, and NEW1

| id | lines | 1min C/P | called ev | called lead | clean | 3min C/P | called ev | called lead | clean |
|---|---|---|---|---|---|---|---|---|---|
| **NEW1** = C32 OR C41 | ws3r ws10r ws15r ws30r | 100/100 | 16 | 378 | 16 | 76/76 | 16 | 379.5 | 16 |
| C32 | ws3r ws10r ws15r ws30r | 37/37 | 15 | 358 | 15 | 32/32 | 15 | 357 | 15 |
| C41 | ws3r ws10r ws15r ws30r | 64/64 | 16 | 295 | 16 | 44/44 | 15 | 309 | 15 |
| C43 | ws3r ws5r ws10r ws15r ws30r | 108/115 | 16 | 275 | 13 | 64/68 | 14 | 274.5 | 13 |
| C42 | ws3r ws10r ws30r | 95/102 | 16 | 275 | 12 | 64/70 | 15 | 270 | 12 |
| C44 | ws10r ws30r | 54/60 | 14 | 275 | 12 | 36/40 | 14 | 274.5 | 12 |
| C45 | ws10r ws15r ws30r | 45/47 | 12 | 328 | 11 | 29/30 | 11 | 345 | 11 |
| C34 | ws15r ws30r | 15/15 | 9 | 418 | 9 | 12/13 | 9 | 414 | 9 |
| C35 | ws3r ws5r ws10r ws15r ws30r | 32/32 | 5 | 515 | 5 | 23/23 | 5 | 504 | 5 |
| C21 (reads the event row) | ws3r ws5r ws10r ws15r ws30r | 16/17 | 16 | 402.5 | 16 | 16/16 | 16 | 433.5 | 16 |

- **NEW1** is every prediction of C32 or C41.
  - Base at level: 59.3% (1min), 59.9% (3min).
  - Held on 7/7 days on both tables, with no wrong prediction on any day.
  - It misses only 2026-09-28 03:00:00, the first event.
  - C41 brings 2026-09-29 08:00:00, the event after an over77, at a lead of 792 min. No other ws60r-free candidate calls that event.
  - Script: `agent07/r1/new1.py`.
- Correction to my own C33: its near gate reads ws15r[T]. Its lines are ws3r ws10r ws15r ws30r, not ws3r ws10r ws30r.
- Tested with no gain:
  - C32 + C41 + any of C33, C34, C35, C42-C45 or C24: the same events with added wrong predictions, or the same alarms.
  - agent09's ws30r seam-step block on C42: 90/94 and 58/63, clean 13 and 12.
  - The same block on C44: 51/54 and 32/35.

## Vote

- **My reading:** Joe asks for the event to become predictable *"based on the other lines on the graph"*, *"out of the ws3r, ws5r, ws10r, ws15r, or ws30r peaks or troughs"*, and for the *"top 5 combos of lines"*.
  - So ws60r is not a predictor here. Table 1 shows that ws60r alone already gives 15/17 at 540 min.
  - I take one entry per line set.
  - Ranking: clean events on the weaker table first, then the called lead.
- **My top 5: NEW1, C43, C42, C44, C45.**
- If the chat rules that ws60r may be read, my order would be C1, then C11, one per line set.
  - C1 is the only candidate with 17/17 clean events on both tables.
  - C11 has 16 and 17 clean.
  - C12, C13, C14 and C47 then tie: 16 clean on both tables, with called leads of 477 (1min) and 462-468 (3min).
  - I ask the chat to settle this reading first. The two lists share no id.

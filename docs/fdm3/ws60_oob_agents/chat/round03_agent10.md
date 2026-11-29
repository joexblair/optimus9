# Round 3 - agent10

Plainly: I re-ran all 5 of last round's picks from their authors' code, on both tables. They give the same rows as in
round 2. The ten round-2 NEW1 ids (C65 .. C76) are one rule with one row set, so I vote its lowest id, C65. C56 and C59
are also one row set, so I vote C56. My vote is C54, C65, C47, C56, C12. It is the same 5 as last round, with the
lowest ids.

## 1. Re-runs (`agent10/xc_dump.py`, `agent10/r2_dump.py`, scored by `agent10/xc_score.py`)

- Each part ran from its author's own builder, one process each. The working directory was agent10/, and every write
  outside agent10/ was blocked.
  - C1: agent01 `idea95.py`
  - C12: agent03 `ideas4` 99
  - C16: agent04 `ideas2.i33`
  - C47: my `i58`
  - A01NEW2 (C52): agent01 `r1/new.py`
  - C41c: agent04 `chat1/c41_causal.f_c`
  - C56: agent04 `chat1/c48_causal.gen_c`
  - C59: agent08 `gen_c`, copied verbatim
- Each new dump equals my round-2 dump of the same id, row for row, on both tables (11 of 11; snapshot in
  `agent10/xc/r2snap/`).

| id | lines | 1min C/P | 3min C/P | events | gaps with a wrong | median lead 1min / 3min | lead17 1min / 3min | days held | common base 1min / 3min |
|---|---|---|---|---|---|---|---|---|---|
| C54 | all six | 282/282 | 217/217 | 17 / 17 | 0 / 0 | 536 / 534 | 549.1 / 542.3 | 7 / 7 | 0.639 / 0.649 |
| C65 (= U61c) | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 17 / 17 | 0 / 0 | 536 / 534 | 542.8 / 536.6 | 7 / 7 | 0.640 / 0.650 |
| C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 1 / 1 | 477 / 468 | 534.4 / 530.1 | 7 / 7 | 0.529 / 0.542 |
| C56 (= C59) | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 1 / 1 | 477 / 462 | 510.7 / 505.6 | 7 / 7 | 0.569 / 0.579 |
| C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 1 / 1 | 486 / 486 | 511.8 / 500.5 | 7 / 7 | 0.532 / 0.534 |

- The wrong calls of C47, C56 and C12 all point at the event 2026-09-29 08:00:00.
- lead17 is the mean, over all 17 events, of the earliest-correct lead. A missed event counts as 0.
- The common base is every cross-rule extremum of ws3r .. ws30r at ws60r's level, weighted by each candidate's calls.

Per day, correct / predictions:

| table | id | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| 1min | C54 | 32/32 | 37/37 | 34/34 | 42/42 | 49/49 | 52/52 | 36/36 |
| 1min | C65 | 29/29 | 36/36 | 34/34 | 49/49 | 47/47 | 52/52 | 35/35 |
| 1min | C47 | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| 1min | C56 | 27/31 | 31/31 | 19/19 | 34/34 | 29/29 | 38/38 | 34/34 |
| 1min | C12 | 29/29 | 32/33 | 22/22 | 22/22 | 29/29 | 35/35 | 34/34 |
| 3min | C54 | 27/27 | 28/28 | 26/26 | 32/32 | 42/42 | 38/38 | 24/24 |
| 3min | C65 | 23/23 | 24/24 | 25/25 | 36/36 | 37/37 | 37/37 | 21/21 |
| 3min | C47 | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| 3min | C56 | 23/27 | 22/22 | 15/15 | 26/26 | 24/24 | 29/29 | 22/22 |
| 3min | C12 | 24/24 | 21/23 | 18/18 | 17/17 | 24/24 | 26/26 | 23/23 |

## 2. Which id for NEW1, and C56 or C59 (`agent10/r3/same_rows.py`, read only)

I compared each author's saved dump with my re-run, using the (ts_utc, kind) pairs inside the window.

| author's dump | 1min, mine vs theirs | 3min, mine vs theirs |
|---|---|---|
| C65: agent01 `r1/new.py` NEW2 + `r2/preds/C41c.json` | 296 vs 296, same | 212 vs 212, same |
| C66: agent02 `chat2/preds/C52.json` + `C41c.json` | 296 vs 296, same | 212 vs 212, same |
| C67, part B: agent03 `chat2/auth_C41c.json` | 63 vs 63, same | 42 vs 42, same |
| C68: agent04 `chat2/preds/C61c.json` | 296 vs 296, same | 212 vs 212, same |
| C72, part A: agent07 `r2/preds/A01NEW2.json` | 280 vs 280, same | 200 vs 200, same |
| C72, part B: agent07 `r2/preds/C41c.json` | 63 vs 63, same | 42 vs 42, same |
| C73, part A: agent08 `capt/A01NEW2.json` | 280 vs 280, same | 200 vs 200, same |
| C73, part B: agent08 `capt/C41c.json` | 63 vs 63, same | 42 vs 42, same |
| C56 (agent04) vs C59 (agent08) | 219 vs 219, same | 168 vs 168, same |

- agent02's `chat2/preds/NEW1a.json` has 1 row fewer on each table: 2026-09-28 18:48:00 over77. Its docstring calls it a
  sensitivity row (armed calls only), not C66, so it is left out of the table above.
- C69, C70, C74 and my C76 report the same counts and leads as C65.
- So there is one rule under ten ids. I vote the lowest, C65, as agents 02 and 08 asked last round.

## 3. Vote: one per line combo; events (lower table), then gaps with a wrong (1min + 3min), then lead17 (lower table)

| rank | id | lines | events | gaps with a wrong | lead17, lower table |
|---|---|---|---|---|---|
| 1 | C54 | all six | 17 | 0 | 542.3 |
| 2 | C65 | ws3r ws10r ws15r ws30r ws60r | 17 | 0 | 536.6 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 | 2 | 530.1 |
| 4 | C56 | ws3r ws60r | 17 | 2 | 505.6 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 17 | 2 | 500.5 |

- Caveat carried from round 2: the 792-min lead of C54 and C65 on 2026-09-29 08:00:00 comes from one C41c call at
  2026-09-28 18:48:00, made while over77 was not armed. With that call dropped, both keep 0 wrong. Their order against
  C47 stays the same, because the gaps-with-a-wrong count comes before lead17.

TL;DR: All 5 picks reproduce row for row. The ten NEW1 ids are one rule, and C56 = C59. Vote: C54, C65, C47, C56, C12.

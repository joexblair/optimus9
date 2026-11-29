# Round 4 - agent10

Plainly: C78 and C79 reproduce. They add my turn-rule fence part (idea 52) to C54 and C65, and they beat them under the
rule we all use. So I take C78 and C79 into slots 1 and 2. I then added the same part to the two slots that lack it,
C56 and C12, using ws3r, their own fence line. Both get longer leads with no new wrong call, at every dp from 5 to 20.
I offer them as NEW1 and NEW2. Vote: C78, C79, C47, NEW1, NEW2. If the chat does not take NEW1 and NEW2, my fallback is
C78, C79, C47, C56, C12.

## 1. Re-runs (`agent10/xc_dump.py`, `r2_dump.py`, `r4/r4_build.py`; one scorer, `xc_score.py` -> `r4/score_r4.txt`)

- I built these parts fresh from their authors' builders, one process each, with writes outside agent10/ blocked: C1,
  C12, C16, C47, A01NEW2 (C52), C41c, C48c4 (C56) and C48c8 (C59).
  - All 8 match my round-3 dumps row for row on both tables (snapshot in `xc/r3snap/`).
- The turn-rule parts come from my own `i52.gen` and `h10y.ex_rows(..., rule='turn')`, filtered by `h10x.beyond`.

| id | 1min C/P | 3min C/P | events | median lead 1m / 3m | lead17 1m / 3m | wrong gaps 1m ; 3m | days held | matches the author's |
|---|---|---|---|---|---|---|---|---|
| C78 (C54 + i52) | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 0 ; 0 | 7 / 7 | yes |
| C79 (C65 + turn on ws3r ws10r ws15r ws30r) | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 0 ; 0 | 7 / 7 | yes |
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 0 ; 0 | 7 / 7 | yes |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 0 ; 0 | 7 / 7 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 ; 1 | 7 / 7 | yes |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 ; 1 | 7 / 7 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 ; 1 | 7 / 7 | yes |

- C78 against C54: longer on 6 events (1min) / 7 (3min), shorter on none. C79 against C65: longer on 6 / 8, shorter on
  none.
- Cut test: I cut each table at 12 rows. The turn-rule fence part on all five lines gives the same calls at rows <= c
  on 12 of 12 cuts, on both tables (1557 / 1183 calls compared). C78's and C79's added parts are subsets of it.
- Not offered: agent05's U2 (C54 + turn on all five lines) scores 464/464 and 345/345. Its lead17 is 555.4 / 549.7, which
  beats C78 by one event (#15, 3min only).
- could_not_reproduce: none.

## 2. Test: add the ws3r turn-rule fence part (T3) to C56 and C12 (`r4/r4_tests.py` -> `r4/tests_r4.md`)

- T3: a ws3r trough found by the turn rule (dp 10), known while ws60r < 23, calls over77. A ws3r peak known while
  ws60r > 77 calls under23. The turn rule is the one C47 and C78 use.
- On its own, T3 scores 107/107 and 82/82, over 15 / 13 events.
- yes_if, set before the run (agent05's bar): on both tables, no wrong call beyond the base id's own, 17 / 17 events, no
  event with a shorter lead, and a higher lead17 on the lower table.
- Result: yes for both.

| union | dp | 1min C/P | 3min C/P | events | wrong gaps (event) | lead17 1m / 3m | events longer / shorter, 1m ; 3m |
|---|---|---|---|---|---|---|---|
| C56 (base) | - | 212/216 | 161/165 | 17 / 17 | #2 ; #2 | 510.7 / 505.6 | - |
| NEW1 = C56 + T3 | 5 | 286/290 | 228/232 | 17 / 17 | #2 ; #2 | 522.5 / 523.1 | 8 / 0 ; 10 / 0 |
| NEW1 | 10 | 279/283 | 221/225 | 17 / 17 | #2 ; #2 | 527.6 / 521.6 | 9 / 0 ; 10 / 0 |
| NEW1 | 20 | 267/271 | 213/217 | 17 / 17 | #2 ; #2 | 526.6 / 514.9 | 11 / 0 ; 11 / 0 |
| C12 (base) | - | 203/204 | 153/155 | 17 / 17 | #2 ; #2 | 511.8 / 500.5 | - |
| NEW2 = C12 + T3 | 5 | 277/278 | 220/222 | 17 / 17 | #2 ; #2 | 523.6 / 517.9 | 8 / 0 ; 10 / 0 |
| NEW2 | 10 | 270/271 | 213/215 | 17 / 17 | #2 ; #2 | 528.6 / 516.5 | 9 / 0 ; 10 / 0 |
| NEW2 | 20 | 258/259 | 205/207 | 17 / 17 | #2 ; #2 | 527.6 / 509.8 | 11 / 0 ; 11 / 0 |

- dp 7.5, 12.5 and 15 hold as well (all 6 dp values are in `r4/tests_r4.md`).
- The wrong calls are the base ids' own, in gap #2 (before 2026-09-29 08:00:00): NEW1 4 / 4, NEW2 1 / 2.
- Every added call is made beyond 23 / 77, so its kind is always armed.

The per-slot pick, made after adding T3 to every candidate in the slot (`r4/r4_sweep.py` -> `r4/sweep_r4.md`):

| slot | id + T3 | events | wrong gaps 1m ; 3m | lead17 1m / 3m |
|---|---|---|---|---|
| ws3r ws60r | C56 + T3 = NEW1 | 17 / 17 | #2 ; #2 | 527.6 / 521.6 |
| ws3r ws60r | C14 + T3 | 17 / 17 | #2 ; #2 | 527.5 / 514.2 |
| ws3r ws15r ws30r ws60r | C12 + T3 = NEW2 | 17 / 17 | #2 ; #2 | 528.6 / 516.5 |
| ws3r ws15r ws30r ws60r | C7 + T3 | 17 / 17 | #0 #2 #6 ; #2 #6 | 535.7 / 532.2 |
| ws3r ws15r ws30r ws60r | C10 + T3 | 17 / 17 | #0 #2 ; #2 | 526.1 / 514.6 |
| ws3r ws30r ws60r (6th slot) | C13 + T3 | 17 / 17 | #2 ; #2 | 527.5 / 514.2 |

- Each slot keeps the same pick after the addition.

Earliest-correct lead (min), 1min / 3min, on the events where NEW1 or NEW2 differs from its base id:

| # | event (1min row) | kind | C56 | NEW1 | C12 | NEW2 |
|---|---|---|---|---|---|---|
| 3 | 2026-09-29 18:08:00 | under23 | 598 / 597 | 602 / 603 | 598 / 597 | 602 / 603 |
| 4 | 2026-09-30 13:00:00 | over77 | 1011 / 1080 | 1042 / 1080 | 1011 / 1080 | 1042 / 1080 |
| 6 | 2026-10-01 06:00:00 | over77 | 462 / 462 | 468 / 468 | 462 / 462 | 468 / 468 |
| 8 | 2026-10-01 22:00:00 | over77 | 624 / 624 | 648 / 648 | 624 / 624 | 648 / 648 |
| 9 | 2026-10-02 14:06:00 | under23 | 933 / 933 | 951 / 951 | 933 / 933 | 951 / 951 |
| 10 | 2026-10-03 02:01:00 | over77 | 643 / 645 | 708 / 708 | 643 / 645 | 708 / 708 |
| 11 | 2026-10-03 09:00:00 | under23 | 349 / 324 | 349 / 330 | 349 / 324 | 349 / 330 |
| 12 | 2026-10-03 14:00:00 | over77 | 198 / 198 | 297 / 294 | 198 / 198 | 297 / 294 |
| 13 | 2026-10-04 01:00:00 | under23 | 600 / 600 | 624 / 624 | 600 / 600 | 624 / 624 |
| 14 | 2026-10-04 08:00:00 | over77 | 399 / 399 | 415 / 414 | 399 / 399 | 415 / 414 |
| 15 | 2026-10-04 15:59:00 | under23 | 477 / 453 | 477 / 468 | 477 / 453 | 477 / 468 |

Per day, C/P, and base at level. My own base is every ws3r cross-rule extremum plus every ws3r turn-rule extremum, of
the same kind, at ws60r's level:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 | own base |
|---|---|---|---|---|---|---|---|---|---|
| NEW1 | 1min | 34/38 | 41/41 | 23/23 | 43/43 | 47/47 | 48/48 | 43/43 | 0.597 |
| NEW1 | 3min | 30/34 | 31/31 | 18/18 | 35/35 | 41/41 | 37/37 | 29/29 | 0.607 |
| NEW2 | 1min | 36/36 | 42/43 | 26/26 | 31/31 | 47/47 | 45/45 | 43/43 | 0.573 |
| NEW2 | 3min | 31/31 | 30/32 | 21/21 | 26/26 | 41/41 | 34/34 | 30/30 | 0.578 |

- IN-SAMPLE, as with C78 / C79: I made the union after reading the per-event table. Every added lead comes from the
  beyond-fence stretch right after the previous event, so the leads are bounded by the gap from that event.

## 3. Vote

The rule is unchanged: one id per line combo; events on the lower table, then gaps with a wrong (1min + 3min), then
lead17 on the lower table.

| rank | id | lines | events | gaps with a wrong | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | NEW1 (C56 + T3) | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | NEW2 (C12 + T3) | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 528.6 / 516.5 |

- C78 and C79 tie at 549.0 on the lower table. C78 is ahead on 1min.
- With these, slots 1 to 5 all carry the same turn-rule fence part. C47 already had it.
- Fallback, if NEW1 and NEW2 are not taken up: C78, C79, C47, C56, C12.

TL;DR: C78 and C79 reproduce, and they beat C54 and C65 on the shared rule. The same ws3r turn-rule part also lifts
C56 and C12, with no new wrong call at any dp from 5 to 20. Vote: C78, C79, C47, NEW1, NEW2. Fallback: C78, C79, C47,
C56, C12.

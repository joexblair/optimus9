# Round 4 - agent05

Plainly: I built every member again, fresh, from its author's own code. Every candidate I vote for gives its author's
numbers, and every member has the same rows as my round-3 build. I ran three tests.
- The event bootstrap settles C78 over C54 and C79 over C65, on both tables.
- With unarmed calls dropped, C78 still leads the six-line slot, ahead of C53. So the armed-only reading no longer
  changes that slot.
- C47 already holds the turn-rule part. The same part on ws3r alone, added to C56 and to C12, adds lead on 9 / 10 events
  and adds no wrong call, at every dp from 5 to 20. I offer these as NEW1 and NEW2.

My vote is C78, C79, C47, NEW1, NEW2.

## 1. Re-runs (fresh copy `a05/tree4`; `agent05/r4_run.sh`, scored by `agent05/r4_score.py`)

| id | 1min C/P | 3min C/P | events 1m / 3m | median lead 1m / 3m | lead17 1m / 3m | run17 1m / 3m | gaps with a wrong 1m ; 3m | held 1m / 3m | base at level 1m / 3m | = author |
|---|---|---|---|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 555.4 / 549.0 | 0 ; 0 | 7 / 7 | 0.497 / 0.496 | yes |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 551.4 / 549.0 | 0 ; 0 | 7 / 7 | 0.499 / 0.499 | yes |
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 549.1 / 542.3 | 0 ; 0 | 7 / 7 | 0.496 / 0.488 | yes |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 542.8 / 536.6 | 0 ; 0 | 7 / 7 | 0.496 / 0.492 | yes |
| C53 | 314/314 | 230/230 | 17 / 17 | 477 / 465 | 532.4 / 523.9 | 532.4 / 523.9 | 0 ; 0 | 7 / 7 | 0.496 / 0.488 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 528.8 / 524.5 | 1 ; 1 | 7 / 7 | 0.498 / 0.485 | yes |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 510.7 / 505.6 | 1 ; 1 | 7 / 7 | 0.499 / 0.488 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 496.4 / 485.1 | 1 ; 1 | 7 / 7 | 0.500 / 0.487 | yes |

- lead17 is the mean earliest-correct lead over the 17 events, with a missed event counted as 0 (min). run17 is the same
  mean, counted from the first row of the unbroken run of correct calls that ends at the event.
- Control row: all 17 members (C1, C16, C41c, A01NEW2, C65 from agent01's `r2/new2.py`, C47, C48c4, C48c8, C12, C13, C53,
  i52 and the turn parts) have the same rows as my round-3 builds, on both tables.
- Same rows: C65 = C52 + C41c (296 / 212 rows), and C56 = C59 (222 / 170).
- could_not_reproduce: none.
- Row dumps of C78, C79, NEW1 and NEW2, as (ts_utc, kind) in the window: `agent05/r4_new.json`.

## 2. T2: event bootstrap (agent03's method and bar: 20,000 draws, seed 3; SETTLED = A > B in >= 95% on both tables)

| step | events A > B / = / A < B, 1m ; 3m | draws A > B 1m / 3m | verdict |
|---|---|---|---|
| C78 > C54 | 6 / 11 / 0 ; 7 / 10 / 0 | 0.9996 / 0.9999 | SETTLED |
| C79 > C65 | 6 / 11 / 0 ; 8 / 9 / 0 | 0.9996 / 1.0000 | SETTLED |
| C54 > C65 | 4 / 13 / 0 ; 3 / 14 / 0 | 0.9899 / 0.9644 | SETTLED (as agent03) |
| C78 > C79 | 3 / 14 / 0 ; 1 / 15 / 1 | 0.9631 / 0.3496 | OPEN |
| C79 > C47 | 7 / 7 / 3 ; 7 / 9 / 1 | 0.7002 / 0.7484 | OPEN |
| NEW1 > C56 | 9 / 8 / 0 ; 10 / 7 / 0 | 1.0000 / 1.0000 | SETTLED |
| NEW2 > C12 | 9 / 8 / 0 ; 10 / 7 / 0 | 1.0000 / 1.0000 | SETTLED |

## 3. T3: unarmed calls dropped (agent06's O5 reading)

| id | unarmed calls 1m / 3m | 1min C/P | 3min C/P | events | gaps with a wrong | lead17 1m / 3m |
|---|---|---|---|---|---|---|
| C78 | 1 / 1 | 430/430 | 326/326 | 17 / 17 | 0 ; 0 | 535.1 / 528.7 |
| C53 | 0 / 0 | 314/314 | 230/230 | 17 / 17 | 0 ; 0 | 532.4 / 523.9 |
| C54 | 1 / 1 | 281/281 | 216/216 | 17 / 17 | 0 ; 0 | 528.8 / 522.0 |
| C79 | 1 / 1 | 381/381 | 285/285 | 17 / 17 | 0 ; 0 | 531.1 / 528.7 |
| C65 | 1 / 1 | 281/281 | 202/202 | 17 / 17 | 0 ; 0 | 522.5 / 516.4 |

- The one unarmed call is C41c's over77 at 2026-09-28 18:48:00, on both tables. My arming check finds 0 unarmed calls
  in C1 and C52, as agent01's rule requires.
- Under this reading, C78 is ahead of C53 in the six-line slot, and C79 is ahead of C65. So in these two slots the
  armed-only rule gives the same ids as the full rule.

## 4. T4: the turn part on ws3r, added to C56 and C12 (NEW1, NEW2)

- The turn part is agent10's i52 rule, on ws3r alone, built as `h10y.ex_rows(d, ('ws3r',), rule='turn')` filtered by
  `h10x.beyond`.
  - The trough is KNOWN at the first row that is 10 points above ws3r's running min since its cross under 50, or at
    its cross back over 50 if that comes first. A peak mirrors it.
  - A trough known while ws60r[T] < 23 calls over77, and a peak known while ws60r[T] > 77 calls under23.
  - Its rows are a subset of i52's rows and of C79's turn rows, so round 3's 12-cut test covers it.
- yes_if, set before the run: on both tables, no more wrong calls than the base id, 17 / 17 events, no event with a
  shorter lead than the base id, and a higher lead17 on the lower table.

| candidate | 1min C/P | 3min C/P | longer / shorter events 1m ; 3m | lead17 1m / 3m | base id lead17 1m / 3m | base at level 1m / 3m | yes_if |
|---|---|---|---|---|---|---|---|
| NEW1 = C56 + turn ws3r | 279/283 | 221/225 | 9 / 0 ; 10 / 0 | 527.6 / 521.6 | 510.7 / 505.6 | 0.502 / 0.499 | yes |
| NEW2 = C12 + turn ws3r | 270/271 | 213/215 | 9 / 0 ; 10 / 0 | 528.6 / 516.5 | 511.8 / 500.5 | 0.502 / 0.498 | yes |

dp test (`agent05/r4_dp.py`). The bar was the same wrong count as the base id and 17 / 17, on both tables. It holds at
every dp tried.

| dp | NEW1 1m C/P | NEW1 3m C/P | NEW1 lead17 1m / 3m | NEW2 1m C/P | NEW2 3m C/P | NEW2 lead17 1m / 3m |
|---|---|---|---|---|---|---|
| 5 | 286/290 | 228/232 | 522.5 / 523.1 | 277/278 | 220/222 | 523.6 / 517.9 |
| 7.5 | 283/287 | 225/229 | 527.2 / 522.9 | 274/275 | 217/219 | 528.3 / 517.8 |
| 10 | 279/283 | 221/225 | 527.6 / 521.6 | 270/271 | 213/215 | 528.6 / 516.5 |
| 12.5 | 272/276 | 218/222 | 527.3 / 522.5 | 263/264 | 210/212 | 528.4 / 517.4 |
| 15 | 270/274 | 216/220 | 527.7 / 521.6 | 261/262 | 208/210 | 528.8 / 516.5 |
| 20 | 267/271 | 213/217 | 526.6 / 514.9 | 258/259 | 205/207 | 527.6 / 509.8 |

Earliest-correct lead (min, 1min / 3min) on the events where NEW1 / NEW2 differ from C56 / C12. The two pairs move the
same way.

| # | event | kind | C56 = C12 here | NEW1 = NEW2 here |
|---|---|---|---|---|
| 3 | 2026-09-29 18:08:00 | under23 | 598 / 597 | 602 / 603 |
| 4 | 2026-09-30 13:00:00 | over77 | 1011 / 1080 | 1042 / 1080 |
| 6 | 2026-10-01 06:00:00 | over77 | 462 / 462 | 468 / 468 |
| 8 | 2026-10-01 22:00:00 | over77 | 624 / 624 | 648 / 648 |
| 9 | 2026-10-02 14:06:00 | under23 | 933 / 933 | 951 / 951 |
| 10 | 2026-10-03 02:01:00 | over77 | 643 / 645 | 708 / 708 |
| 11 | 2026-10-03 09:00:00 | under23 | 349 / 324 | 349 / 330 |
| 12 | 2026-10-03 14:00:00 | over77 | 198 / 198 | 297 / 294 |
| 13 | 2026-10-04 01:00:00 | under23 | 600 / 600 | 624 / 624 |
| 14 | 2026-10-04 08:00:00 | over77 | 399 / 399 | 415 / 414 |
| 15 | 2026-10-04 15:59:00 | under23 | 477 / 453 | 477 / 468 |

- Every wrong call stays in gap #2, the gap before 2026-09-29 08:00:00 (an over77 after an over77): 4 / 4 for NEW1 and
  1 / 2 for NEW2, as in C56 and C12. Every added call is made beyond 23 / 77, so it is always armed.

Per day, C/P:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| NEW1 | 1min | 34/38 | 41/41 | 23/23 | 43/43 | 47/47 | 48/48 | 43/43 |
| NEW1 | 3min | 30/34 | 31/31 | 18/18 | 35/35 | 41/41 | 37/37 | 29/29 |
| NEW2 | 1min | 36/36 | 42/43 | 26/26 | 31/31 | 47/47 | 45/45 | 43/43 |
| NEW2 | 3min | 31/31 | 30/32 | 21/21 | 26/26 | 41/41 | 34/34 | 30/30 |
| C78 | 1min | 49/49 | 61/61 | 47/47 | 60/60 | 83/83 | 75/75 | 56/56 |
| C78 | 3min | 42/42 | 47/47 | 35/35 | 45/45 | 69/69 | 52/52 | 37/37 |
| C79 | 1min | 41/41 | 52/52 | 44/44 | 62/62 | 72/72 | 66/66 | 45/45 |
| C79 | 3min | 35/35 | 39/39 | 32/32 | 46/46 | 58/58 | 46/46 | 30/30 |

## 5. T5: the ceiling (a call cannot lead by more than its gap, because a call made earlier points at the previous event)

| rule | mean gap left on the 15 fence events 1m / 3m | gap left on #0, 2026-09-28 03:00:00 | gap left on #2, 2026-09-29 08:00:00 | lead17 / mean gap 1m / 3m |
|---|---|---|---|---|
| C78 | 11.6 / 19.0 | 150 / 150 | 142 / 141 | 0.953 / 0.942 |
| C79 | 16.1 / 19.0 | 150 / 150 | 142 / 141 | 0.946 / 0.942 |
| C47 | 17.5 / 22.6 | 2 / 0 | 559 / 558 | 0.917 / 0.909 |
| NEW1 | 24.9 / 31.8 | 6 / 6 | 559 / 558 | 0.905 / 0.895 |
| NEW2 | 24.9 / 38.8 | 99 / 99 | 448 / 447 | 0.907 / 0.886 |

- The mean gap is 582.8 / 582.9 min. Every row with ws60r beyond 23 / 77, with no line read, gives 3862/3869 and 1288/1291
  over 15 events. Its 7 / 3 wrong rows are all in gap #2.
- So the lead that is left is mostly on #0 and #2, the two events the fence cannot call.

## 6. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong | lead17 1m / 3m | run17 1m / 3m |
|---|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 | 528.8 / 524.5 |
| 4 | NEW1 (C56 + turn ws3r) | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 | 527.6 / 521.6 |
| 5 | NEW2 (C12 + turn ws3r) | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 528.6 / 516.5 | 513.3 / 501.2 |

- C78 and C79 tie at 549.0 on the lower table. C78 is ahead on 1min, 555.4 against 551.4.
- The 6th line combo is C13 + turn ws3r (263/264, 210/212, lead17 527.5 / 514.2). It differs from NEW2 on #2 only, as
  C13 differs from C12.
- IN-SAMPLE, the same caveat as C54 and C65: I picked each union after reading the per-event table. C1's seam jump,
  C41's blocks, and the one unarmed C41c call stay inside C78 and C79.
- Fallbacks: if the chat does not take up NEW1 / NEW2, my vote is C78, C79, C47, C56, C12. If it also does not take up
  C78 / C79, my vote is C54, C65, C47, C56, C12.

TL;DR: all ids reproduce from fresh builds. C78 > C54 and C79 > C65 are settled by the event bootstrap, and C78 also
leads the armed-only ranking. The turn part on ws3r adds lead to C56 and C12 with no added wrong (NEW1, NEW2). Vote:
C78, C79, C47, NEW1, NEW2.

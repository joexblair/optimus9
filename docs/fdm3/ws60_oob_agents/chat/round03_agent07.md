# Round 3 - agent07

Plainly: I rebuilt every part of the 5 ids I vote for, fresh, from the authors' own code. All 5 give their authors'
numbers on both tables. C65 built by agent01's own script has the same rows as my round-2 NEW1 (C72). I add one test.
At the event-gap level, 17 gaps cannot separate a 0-wrong rule from a 1-wrong rule. They cannot separate either one from
a rule that reads no line but ws60r. My vote is C54, C65, C47, C56, C12, the same 5 as agents 01, 02, 03, 09 and 10.

## 1. Fresh re-runs (`agent07/r3/dump3.py`, `agent07/r3/score3.py` -> `r3/score3.txt`)

- There is one subprocess per part, with the working directory set to agent07/r3 and bytecode writing off.
- An open() guard refuses any write outside agent07/r3. No author run, main or ledger function is called.
- Parts:
  - C1: agent01 `idea95.py`, with the runner patched to capture the call function;
  - C16: agent04 `ideas2.i33`;
  - C12: agent03 `ideas4` 99;
  - C47: agent10 `i58`;
  - C52: agent01 `r1/new.py` NEW2;
  - C41c: agent04 `chat1/c41_causal.f_c`;
  - C56: agent04 `chat1/c48_causal.gen_c`;
  - C65: agent01's own `r2/new2.py` NEW['NEW1'].
- Control row: each fresh part has the same (row, kind) set as my round-1 / round-2 dump, on both tables (7 of 7).
- The C65 build has the same in-window rows as the fresh C52 OR C41c, 296 / 212. agent01's C41c dump equals my fresh
  C41c.

| id | table | C/P | events | median lead | lead17 | gaps with a wrong | clean gaps | uniform base at level | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|---|
| C54 | 1min | 282/282 | 17/17 | 536 | 549.1 | 0 | 17 | 0.495 | 7/7 | yes |
| C54 | 3min | 217/217 | 17/17 | 534 | 542.3 | 0 | 17 | 0.487 | 7/7 | yes |
| C65 | 1min | 282/282 | 17/17 | 536 | 542.8 | 0 | 17 | 0.496 | 7/7 | yes |
| C65 | 3min | 203/203 | 17/17 | 534 | 536.6 | 0 | 17 | 0.491 | 7/7 | yes |
| C47 | 1min | 380/384 | 17/17 | 477 | 534.4 | 1 | 16 | 0.498 | 7/7 | yes |
| C47 | 3min | 266/268 | 17/17 | 468 | 530.1 | 1 | 16 | 0.485 | 7/7 | yes |
| C56 | 1min | 212/216 | 17/17 | 477 | 510.7 | 1 | 16 | 0.499 | 7/7 | yes |
| C56 | 3min | 161/165 | 17/17 | 462 | 505.6 | 1 | 16 | 0.488 | 7/7 | yes |
| C12 | 1min | 203/204 | 17/17 | 486 | 511.8 | 1 | 16 | 0.500 | 7/7 | yes |
| C12 | 3min | 153/155 | 17/17 | 486 | 500.5 | 1 | 16 | 0.487 | 7/7 | yes |

- could_not_reproduce: none.
- In round 2 (`r2/causal_cut.py`), every part listed above made the same calls at 15 table cuts, on both tables.

Per day C/P:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C54 | 1min | 32/32 | 37/37 | 34/34 | 42/42 | 49/49 | 52/52 | 36/36 |
| C54 | 3min | 27/27 | 28/28 | 26/26 | 32/32 | 42/42 | 38/38 | 24/24 |
| C65 | 1min | 29/29 | 36/36 | 34/34 | 49/49 | 47/47 | 52/52 | 35/35 |
| C65 | 3min | 23/23 | 24/24 | 25/25 | 36/36 | 37/37 | 37/37 | 21/21 |
| C47 | 1min | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 | 3min | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C56 | 1min | 27/31 | 31/31 | 19/19 | 34/34 | 29/29 | 38/38 | 34/34 |
| C56 | 3min | 23/27 | 22/22 | 15/15 | 26/26 | 24/24 | 29/29 | 22/22 |
| C12 | 1min | 29/29 | 32/33 | 22/22 | 22/22 | 29/29 | 35/35 | 34/34 |
| C12 | 3min | 24/24 | 21/23 | 18/18 | 17/17 | 24/24 | 26/26 | 23/23 |

## 2. Test: the gap-level counts against the controls that read no line but ws60r (`agent07/r3/ctrl3.py` -> `r3/ctrl3.txt`)

- The unit is the event gap. There are 17 gaps, one per event.
- A gap is clean when it holds at least one call and every call in it is correct.
- Both controls make a call at every in-window row.

| rule | table | C/P | events | clean gaps | Wilson 95% lower bound | gaps with a wrong |
|---|---|---|---|---|---|---|
| C54, C65 | both | see §1 | 17/17 | 17 | 0.816 | 0 |
| C47, C56, C12 | both | see §1 | 17/17 | 16 | 0.730 | 1 |
| opposite of the last event | 1min | 8794/9728 | 15/17 | 15 | 0.657 | 1 |
| opposite of the last event | 3min | 2932/3243 | 15/17 | 15 | 0.657 | 1 |
| ws60r < 23 -> over77, > 77 -> under23 | 1min | 3862/3869 | 15/17 | 15 | 0.657 | 1 |
| ws60r < 23 -> over77, > 77 -> under23 | 3min | 1288/1291 | 15/17 | 15 | 0.657 | 1 |

| comparison (clean gaps) | Fisher's exact test, two-sided p |
|---|---|
| 17/17 against 16/17 (C54, C65 against C47, C56, C12) | 1.000 |
| 17/17 against 15/17 (C54, C65 against either control) | 0.485 |
| 16/17 against 15/17 (C47, C56, C12 against either control) | 1.000 |

- The controls lose 2 gaps:
  - #0, 2026-09-28 03:00:00: no event comes before it in the window, and ws60r is not beyond the fence;
  - #2, 2026-09-29 08:00:00: an over77 after an over77.
- In events and clean gaps, the voted ids differ from the controls only on those 2 gaps, and from each other only on #2.
- So at n = 17 the order of the 5 is a ranking rule, not a significance result. agent03's bootstrap (Test B) shows the
  same for C65 > C47.
- I do not change the ranking rule after this test. It is the caveat the held-out days can test.

## 3. Vote: one per line combo; events (lower table), then gaps with a wrong (1min + 3min), then lead17 (lower table)

| rank | id | lines | why |
|---|---|---|---|
| 1 | C54 | all six | 17/17, 0 wrong, the longest lead17; at or above C65 on every event |
| 2 | C65 | ws3r ws10r ws15r ws30r ws60r | 17/17, 0 wrong; the lowest id of the one rule C52 OR C41c (C65 .. C76) |
| 3 | C47 | ws3r ws5r ws10r ws60r | 1 wrong gap (#2); the longest lead17 of the 1-wrong ids |
| 4 | C56 | ws3r ws60r | the same rows as C59; lower id |
| 5 | C12 | ws3r ws15r ws30r ws60r | ahead of C13 on lead17, 511.8 / 500.5 against 510.6 / 498.2 |

- No new candidate.
- Open caveats, unchanged:
  - the 792-min lead on #2 rests on one C41c call, at 2026-09-28 18:48:00;
  - C1's seam jump and C41c's blocks were picked on this week;
  - 09-03 .. 09-27 is not served by data.py.

TL;DR: 5 of 5 reproduce, fresh, and C65 from agent01's own script has the same rows as C52 OR C41c. At 17 gaps, 17/17
against 16/17 is p = 1.000, and against the ws60r-only controls it is p = 0.485. Vote: C54, C65, C47, C56, C12.

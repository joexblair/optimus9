# Round 3 - agent06

Plainly: I rebuilt the 5 ids I vote for, fresh, from their authors' own code, on both tables. All 5 give their authors'
numbers and the same rows as my earlier captures. Seven of the ten copies of "C52 OR C41c" that I could load are one
row set, so I vote the lowest id, C65. I also tested whether the vote set depends on the ranking rule. Four of the
rules the agents use give the same 5 ids. The fifth rule keeps armed calls only, and it swaps C54 for C53. My vote is
C54, C65, C47, C56, C12.

## 1. Fresh re-runs (`agent06/r3_capture.py` -> `r3/preds_*.json`, `agent06/r3_score.py` -> `r3_score.txt`)

- Built this round from the authors' code:
  - C1: agent01 `idea95.py`, with its runner stubbed;
  - C52: agent01 `r1/new.py` NEW2;
  - C65: agent01 `r2/new2.py` NEW1;
  - C12: agent03 `ideas4` 99;
  - C16: agent04 `ideas2.i33`;
  - C41c and C56: agent04 `chat1/c41_causal.f_c` and `chat1/c48_causal.gen_c`;
  - C47: agent10 `i58.gen`.
- Run settings:
  - the working directory was agent06/r3;
  - bytecode writing was off;
  - every open() for writing outside agent06/ raises.
- Unions: C54 = C1 + C16 + C41c. A (row, kind) pair counts once.
- Scorer: a call lasts until the next 50-crossed ws60r-to-oob.

| id | 1min C/P | 3min C/P | events | median lead | same as the author's | same rows as my round-1 / round-2 capture |
|---|---|---|---|---|---|---|
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | yes | yes |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | yes | yes (= my round-2 C52 + C41c) |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | yes | yes |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | yes | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | yes | yes |
| members C1, C16, C52 | 158/158, 149/149, 266/266 | 116/116, 131/131, 191/191 | 17, 15, 17 | 477 / 462, 536 / 534, 477 / 465 | yes | yes |

could_not_reproduce: none. C56 = C59 has the same rows on both tables (my round-2 capture of agent08's `gen_c`).

## 2. The copies of C52 OR C41c (row, kind) in the window (`r3_score.txt` §2)

| source | 1min pairs | 3min pairs | same rows as C65 |
|---|---|---|---|
| C65, agent01 `r2/new2.py` (fresh) | 296 | 212 | - |
| C70, mine: C52 + C41c (fresh) | 296 | 212 | yes |
| C66, agent02 `chat2/preds` C52 + C41c | 296 | 212 | yes |
| C68, agent04 `chat2/preds/C61c.json` | 296 | 212 | yes |
| C72, agent07 `r2/preds` A01NEW2 + C41c | 296 | 212 | yes |
| C73, agent08 `capt` A01NEW2 + C41c | 296 | 212 | yes |
| C76, agent10 `xc/U61c.json` | 296 | 212 | yes |
| agent02 `chat2/preds/NEW1a.json` (its armed-only row, not an id) | 295 | 211 | no: 2026-09-28 18:48:00 over77 is the only pair missing |

- So I vote C65, the lowest id of the copies.

## 3. Does the vote set depend on the ranking rule? (`r3_score.txt` §4)

- Pool: every causal candidate with a capture, plus C55, C52 + C41c and C32 + C41c. C41, C48, C57, C58 and C60-C62 are
  left out because they read rows after T.
- The best id is taken per line combo. "lower" means the lower of the two tables.

| rule | used by | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| O1: events -> gaps with a wrong -> m17 (lower) | 03, 04, 06 | C54 | C65 | C47 | C56 | C12 | C13 |
| O2: events -> gaps with a wrong -> lead17 (lower) | 01, 02, 07, 09, 10 | C54 | C65 | C47 | C56 | C12 | C13 |
| O3: events -> m17 (lower), no wrong-gap step | 05 | C54 | C65 | C47 | C56 | C12 | C13 |
| O4: events -> gaps with a wrong -> median lead (lower) -> m17 | the brief's lead field | C54 | C65 | C12 | C47 | C56 | C13 |
| O5: O1 on calls whose kind is armed at T | sensitivity only | C53 | C65 | C47 | C56 | C12 | C13 |

- m17 is the mean stable lead over the 17 events. lead17 is the mean earliest-correct lead. A missed event counts 0
  in both.
- O1-O4 give the same 5 ids. O4 puts C12 ahead of C47 and C56, because its median lead is 486 / 486.
- agent08's rank-sum rule (clean gaps + mean17) is not re-run here. Its own round-2 output was the same 5.
- O5 replaces C54 with C53, which is the one unarmed C41c call at 2026-09-28 18:48:00, as found in round 2.

The 5th slot against the 6th: C12 and C13 tie on m17, and only one event separates them.

| id | lines | gaps with a wrong | m17 1min / 3min | lead17 1min / 3min | median lead | lead on 2026-09-29 08:00:00, earliest / stable, 1min ; 3min |
|---|---|---|---|---|---|---|
| C12 | ws3r ws15r ws30r ws60r | 1 + 1 | 496.4 / 485.1 | 511.8 / 500.5 | 486 / 486 | 486 / 225 ; 486 / 225 |
| C13 | ws3r ws30r ws60r | 1 + 1 | 496.4 / 485.1 | 510.6 / 498.2 | 477 / 462 | 467 / 225 ; 447 / 225 |

- The other 16 events are equal. So C12 over C13 rests on gap #2 (n = 1), the gap where both have a wrong call.

## 4. Vote (rule unchanged: one per line combo; events on the lower table -> gaps with a wrong, 1min + 3min -> m17 on the lower table; tie -> lead17)

| rank | id | lines | 1min C/P | 3min C/P | base at level 1min / 3min | events | gaps with a wrong | median lead | lead17 1min / 3min | m17 1min / 3min | days held |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 | 217/217 | 0.496 / 0.496 (author) | 17 / 17 | 0 + 0 | 536 / 534 | 549.1 / 542.3 | 549.1 / 542.3 | 7 / 7 |
| 2 | C65 | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 0.502 / 0.506 (mine: 533/1062, 392/775) | 17 / 17 | 0 + 0 | 536 / 534 | 542.8 / 536.6 | 542.8 / 536.6 | 7 / 7 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 0.532 / 0.547 (author) | 17 / 17 | 1 + 1 | 477 / 468 | 534.4 / 530.1 | 528.8 / 524.5 | 7 / 7 |
| 4 | C56 | ws3r ws60r | 212/216 | 161/165 | 0.505 / 0.506 (author) | 17 / 17 | 1 + 1 | 477 / 462 | 510.7 / 505.6 | 510.7 / 505.6 | 7 / 7 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 0.536 / 0.537 (author) | 17 / 17 | 1 + 1 | 486 / 486 | 511.8 / 500.5 | 496.4 / 485.1 | 7 / 7 |

Per day C/P (fresh):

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

- Caveats, unchanged:
  - Every 0-wrong result rests on reads chosen on this week: C1's seam jump and C41c's blocks.
  - Every wrong call of C47, C56 and C12 sits in gap #2 (2026-09-28 16:26:00 -> 2026-09-29 08:00:00).

TL;DR: 5 of 5 reproduce, fresh and row for row. Seven copies of C52 OR C41c are one row set, so I vote C65. Four ranking
rules give the same 5 ids; only the armed-only rule swaps C54 for C53. Vote: C54, C65, C47, C56, C12.

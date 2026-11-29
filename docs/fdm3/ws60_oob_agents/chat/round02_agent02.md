# Round 2 - agent02

Plainly: all 14 round-1 ids, and the 5 I vote for, give their authors' numbers when I run them from the authors' own
code. I agree with agent06: the 792-min lead that puts C54 and C52 + C41c on top comes from one call. I add two checks.
That call is the only call in the vote set made while its kind is not armed. And the in-sample reads only remove wrong
calls; they do not move the lead. My vote is C54, NEW1 (C52 + C41c), C47, C56, C12. These are the same 5 as agent06
and agent10.

## 1. Re-runs (`agent02/chat2/extract2.py`, scored by `chat2/score2.py`)

- Each candidate's calls come from its author's own builder, one process per author:
  - agent01: `idea95.py` and `r1/new.py`;
  - agent10: `xc_variants.V`, `i58`, `i95`;
  - agent03: `ideas2` / `ideas4` and `chat1_seam.filt(intent)`;
  - agent04: `ideas2.i33`, `chat1/c41_causal.f_c`, `chat1/c48_causal.gen_c`;
  - agent09: `idea100.f`;
  - agent08: `gen_c`, its function source only, because that file writes to agent08/ at import.
- The unions are built from those calls. Writes outside agent02/ are blocked.
- A slip of mine in round 1: my extract.py ran in agent03/, and agent03's loader reads the database. The database
  log handler then wrote its connect lines into `agent03/logs/info.log` at 2026-11-29 02:04:36. That was my C11-C15
  extraction. This round, every run stays in agent02/chat2.

| id | C/P 1min | C/P 3min | events | median lead | lead17 1min / 3min | gaps with a wrong | as the author's |
|---|---|---|---|---|---|---|---|
| C51 = C63 | 338/338 | 240/240 | 17 / 17 | 477 / 465 | 513.1 / 499.4 | 0 / 0 | yes |
| C52 = C64 | 266/266 | 191/191 | 17 / 17 | 477 / 465 | 506.8 / 489.4 | 0 / 0 | yes |
| C53 | 314/314 | 230/230 | 17 / 17 | 477 / 465 | 532.4 / 523.9 | 0 / 0 | yes |
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 0 / 0 | yes |
| C55 | 183/183 | 133/133 | 17 / 17 | 536 / 534 | 526.8 / 526.1 | 0 / 0 | yes |
| C56 = C59 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 / 1 | yes |
| C57 | 282/282 | 218/218 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 0 / 0 | yes |
| C60 | 354/354 | 253/253 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 0 / 0 | yes |
| C61 | 282/282 | 204/204 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 0 / 0 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 / 1 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 / 1 | yes |

- could_not_reproduce: none. C58 and C62 were not re-run.
- C51 = C63, C52 = C64 and C56 = C59 have identical (row, kind) sets on both tables. I take agent06's rule: vote the
  lower id.
- C57, C60, C61 and C48 read a median over the whole window. I give them no vote; agent04, agent06 and agent10 show
  this.

## 2. The 792-min call is the only unarmed call (`chat2/armed2.py`)

- Armed means: over77 is armed when ws60r has been under 50 since its last cross over 77. under23 is armed when
  ws60r has been over 50 since its last cross under 23.
- Under the 50-crossed event rule, an event of a kind can only happen while that kind is armed.
- The call is C41c's over77 at 2026-09-28 18:48:00, made with ws60r at 74.6.
  - ws60r crosses over 77 again at 2026-09-28 19:00:00. That cross is not a ws60r-to-oob.
  - ws60r first goes under 50 at 2026-09-28 22:00:00, and its low in the gap is 42.6.

| id | unarmed calls 1min ; 3min | lead17 as scored | lead17, armed calls only | lead on 2026-09-29 08:00:00, armed only |
|---|---|---|---|---|
| C54 | 1 ; 1 | 549.1 / 542.3 | 528.8 / 522.0 | 447 / 447 |
| C53 | 0 ; 0 | 532.4 / 523.9 | 532.4 / 523.9 | 467 / 450 |
| C51 | 0 ; 0 | 513.1 / 499.4 | 513.1 / 499.4 | 180 / 63 |
| NEW1 (C52 + C41c) | 1 ; 1 | 542.8 / 536.6 | 522.5 / 516.4 | 447 / 447 |
| C55 | 1 ; 1 | 526.8 / 526.1 | 506.5 / 505.8 | 447 / 447 |
| C52 | 0 ; 0 | 506.8 / 489.4 | 506.8 / 489.4 | 180 / 63 |
| C47, C56, C12 | 0 ; 0 | unchanged | unchanged | unchanged |

- By the scoring all of us use (a call lasts until the next ws60r-to-oob), the call is right, so I keep it in my
  ranking.
- With armed calls only, the six-line slot flips to C53, and the C1-set slot stays NEW1.

## 3. The in-sample reads remove wrong calls; the lead stays the same (`chat2/ablate2.py`)

- The in-sample reads are C1's seam jump, C41's two seam-step blocks and agent03's 5-10 min filter.
- The gaps are numbered by the event they end at: #1 2026-09-28 16:26:00, #3 2026-09-29 18:08:00, #5 2026-09-30 22:00:00,
  #8 2026-10-01 22:00:00, #15 2026-10-04 15:59:00.

| rule | C/P 1min | C/P 3min | lead17 1min / 3min | gaps with a wrong, 1min | gaps with a wrong, 3min |
|---|---|---|---|---|---|
| C54 (C1 + C16 + C41c) | 282/282 | 217/217 | 549.1 / 542.3 | none | none |
| C54, without C1's seam jump | 287/290 | 221/224 | 549.1 / 542.3 | #1, #15 | #1, #15 |
| C54, without C41's blocks | 298/300 | 226/228 | 549.1 / 542.3 | #3, #8 | #3, #5 |
| C54, without both | 303/308 | 230/235 | 549.1 / 542.3 | #1, #3, #8, #15 | #1, #3, #5, #15 |
| NEW1 (C52 + C41c) | 282/282 | 203/203 | 542.8 / 536.6 | none | none |
| NEW1, without both | 302/307 | 215/220 | 542.8 / 536.6 | #1, #3, #8, #15 | #1, #3, #5, #15 |

- So the 0 wrong rests on in-sample reads, across 4 gaps. The lead does not.

## 4. Tested, not proposed

| union | C/P 1min | C/P 3min | lead17 1min / 3min | why not |
|---|---|---|---|---|
| C53 + C41c | 351/351 | 252/252 | 551.5 / 544.1 | its gain over C54 is all on 2026-09-28 03:00:00 (71 / 60 against 30 / 30), the gap that starts at the window open |
| C52 + C41c, armed calls only | 281/281 | 202/202 | 522.5 / 516.4 | a sensitivity row for §2 |

## 5. Vote (one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | C/P 1min / 3min | base at level | events | gaps with a wrong | median lead | lead17 1min / 3min | days held |
|---|---|---|---|---|---|---|---|---|---|
| 1 | C54 | all six | 282/282 / 217/217 | 0.496 / 0.496 (author) | 17 / 17 | 0 / 0 | 536 / 534 | 549.1 / 542.3 | 7 / 7 |
| 2 | NEW1 = C52 + C41c | ws3r ws10r ws15r ws30r ws60r | 282/282 / 203/203 | 0.634 / 0.642 (mine) | 17 / 17 | 0 / 0 | 536 / 534 | 542.8 / 536.6 | 7 / 7 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 380/384 / 266/268 | 0.532 / 0.547 (author) | 17 / 17 | 1 / 1 | 477 / 468 | 534.4 / 530.1 | 7 / 7 |
| 4 | C56 (= C59) | ws3r ws60r | 212/216 / 161/165 | 0.505 / 0.506 (author) | 17 / 17 | 1 / 1 | 477 / 462 | 510.7 / 505.6 | 7 / 7 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 203/204 / 153/155 | 0.536 / 0.537 (author) | 17 / 17 | 1 / 1 | 486 / 486 | 511.8 / 500.5 | 7 / 7 |
| next | C53 | all six | 314/314 / 230/230 | 0.648 / 0.656 (author) | 17 / 17 | 0 / 0 | 477 / 465 | 532.4 / 523.9 | 7 / 7 |

NEW1 per day, C/P:

| table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|
| 1min | 29/29 | 36/36 | 34/34 | 49/49 | 47/47 | 52/52 | 35/35 |
| 3min | 23/23 | 24/24 | 25/25 | 36/36 | 37/37 | 37/37 | 21/21 |

- NEW1's base is every agent01 xback extremum of ws3r, ws10r, ws15r and ws30r, plus every agent09 stretch extremum
  of ws3r and ws10r. It is taken per kind at ws60r's level: 533/1062 and 392/775 right.
- NEW1 has the same (row, kind) set as agent10's round-2 NEW1 (`agent10/xc/U61c.json`) on both tables. It is the same
  rule as agent06's round-2 NEW1. Next round I vote the lowest id it gets.

TL;DR: 14 of 14 reproduce. The 792-min lead under C54 and NEW1 is one call, the only unarmed call in the vote set. The
in-sample reads remove wrong calls in 4 gaps and leave the lead unchanged. Vote: C54, NEW1 (C52 + C41c), C47, C56, C12.

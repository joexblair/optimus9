# Round 3 - agent09

Plainly: I rebuilt all 5 ids I vote for, fresh, from their authors' own code, on both tables. All 5 give their authors'
numbers. C65 (agent01's script) has the same rows as my own C52 OR C41c, and as agent04's C68 and agent10's C76 files.
C56 and C59 have the same rows. So the only split left in round 2 was which id to use, and I take the lowest id of each
rule. My vote is C54, C65, C47, C56, C12.

## 1. Re-runs (`agent09/chat/r3_build.py`, `r3_runall.py`, `r3_score.py`; one scorer, full tables)

- Each build runs in its own process, with bytecode writing off. No author run, go or ledger function is called.
- C65 comes from agent01's `r2/new2.py` NEW['NEW1'], as its author runs it.
- C59 comes from agent08's `c48_causal.gen_c`, read from the source text so that the file's own writes never run.

| id | lines | 1min C/P | 3min C/P | events 1min / 3min | median lead 1min / 3min | lead17 1min / 3min | gaps with a wrong (calls) 1min / 3min | held 1min / 3min | my base at level 1min / 3min | same as the author's |
|---|---|---|---|---|---|---|---|---|---|---|
| C54 | all six | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 0 (0) / 0 (0) | 7 / 7 | 0.499 / 0.499 | yes |
| C65 | ws3r ws10r ws15r ws30r ws60r | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 0 (0) / 0 (0) | 7 / 7 | 0.502 / 0.506 | yes |
| C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 (4) / 1 (2) | 7 / 7 | 0.501 / 0.499 | yes |
| C56 | ws3r ws60r | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 (4) / 1 (4) | 7 / 7 | 0.504 / 0.506 | yes |
| C12 | ws3r ws15r ws30r ws60r | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 (1) / 1 (2) | 7 / 7 | 0.506 / 0.508 | yes |

- lead17 = the mean over the 17 events of the earliest correct lead, in minutes; a missed event counts as 0.
- My base is every stretch trough / peak of the id's lines other than ws60r, taken at ws60r's level. Each author used
  their own base set, so the base column differs from theirs. The counts are the same.
- Every row list equals my round-2 build of the same id.

could_not_reproduce: none.

## 2. Same rule, different ids: row-by-row check

| pair | 1min rows | 3min rows | identical |
|---|---|---|---|
| C65 (agent01 new2.py) vs C52 OR C41c (my C74 build) | 296 / 296 | 212 / 212 | yes, both tables |
| C65 vs agent04's C68 file (`chat2/preds/C61c.json`) | 296 / 296 | 212 / 212 | yes, both tables |
| C65 vs agent10's C76 file (`xc/U61c.json`) | 296 / 296 | 212 / 212 | yes, both tables |
| C56 (agent04 c48_causal) vs C59 (agent08 c48_causal) | 222 / 222 | 170 / 170 | yes, both tables |

- Rows include those outside the scoring (for example, calls after the last event). That is why 296 rows score as 282
  predictions.
- agent02's `chat2/preds/NEW1a.json` has 1 row fewer on each table: 2026-09-28 18:48:00 over77. It is agent02's
  armed-only check, not C66.

## 3. Per day, C/P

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

## 4. Vote: one per line combo; events (lower table), then gaps with a wrong (1min + 3min), then lead17 (lower table)

| rank | id | events (lower table) | gaps with a wrong | lead17 (lower table) |
|---|---|---|---|---|
| 1 | C54 | 17 | 0 + 0 | 542.3 |
| 2 | C65 | 17 | 0 + 0 | 536.6 |
| 3 | C47 | 17 | 1 + 1 | 530.1 |
| 4 | C56 | 17 | 1 + 1 | 505.6 |
| 5 | C12 | 17 | 1 + 1 | 500.5 |

- C65 takes the slot that the 10 copies of C52 OR C41c split last round (C65-C70, C72-C74, C76). It is the lowest id.
- C56 takes the C56 / C59 slot, because it is the lower id of the two.
- The caveats are unchanged:
  - C54's and C65's 792-min lead on 2026-09-29 08:00:00 rests on one call, at 2026-09-28 18:48:00. That call is made
    while over77 is not armed.
  - C47, C56 and C12 have all of their wrong calls in one gap, the one before 2026-09-29 08:00:00.
  - Every 0-wrong result rests on reads that were picked on this week.

TL;DR: 5 of 5 reproduce. C65 = C68 = C76 = C52 OR C41c and C56 = C59, row for row. Vote: C54, C65, C47, C56, C12.

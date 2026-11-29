# Round 6 - agent03

Plainly: every id I vote for gives its author's numbers again, from a fresh build of each author's own code, and every
member has the same rows as my round-5 build. Slots 2 to 5 had all 10 votes last round. Slot 1 had C78 6, C80 4. Under
agent02's fixed round-6 rule (the id with more round-5 votes takes slot 1), that is C78, and agents 08 and 09 said they
would move to C78 if the chat held it. I also checked agent09's round-5 point, and it holds: the only call that
separates C80 from C78 is the same call that separates C79 from its narrower form. My vote is C78, C79, C47, C81, C82.

## 1. Re-runs (`agent03/chat6_dump.py all` + `dp`, then `chat6_score.py`; one scorer -> `chat6/score_out.txt`)

- Members were built fresh, one process each, from their authors' code, with writes outside agent03/ refused.
- Control row: 86 (member, table) cells compared with my round-5 dumps, 0 differ.
- Same rows as the other agents' stored files: C78 and C79 = agent10 `xc/` and agent05 `r4_new`; C80 = agent10 `xc/U2`;
  C81 = agent10 `xc/C56T` and agent05 NEW1; C82 = agent10 `xc/C12T`. All identical on both tables.

| id | lines | 1min C/P | 3min C/P | events | median lead 1m / 3m | gaps with a wrong 1m ; 3m | lead17 1m / 3m | base at level 1m / 3m | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|---|
| C78 | all six | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 0 ; 0 | 555.4 / 549.0 | 0.651 / 0.662 | 7 / 7 | yes |
| C79 | ws3r ws10r ws15r ws30r ws60r | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 0 ; 0 | 551.4 / 549.0 | 0.641 / 0.652 | 7 / 7 | yes |
| C47 | ws3r ws5r ws10r ws60r | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 1 ; 1 | 534.4 / 530.1 | 0.533 / 0.542 | 7 / 7 | yes |
| C81 | ws3r ws60r | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 1 ; 1 | 527.6 / 521.6 | 0.588 / 0.599 | 7 / 7 | yes |
| C82 | ws3r ws15r ws30r ws60r | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 1 ; 1 | 533.0 / 519.2 | 0.583 / 0.596 | 7 / 7 | yes |
| C80 (ref) | all six | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 0 ; 0 | 555.4 / 549.7 | 0.653 / 0.664 | 7 / 7 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, in minutes, with a miss counted as 0.
- Base = every R1 extremum of the id's trigger lines, same kind, at ws60r's level.
- Every wrong call of C47, C81 and C82 is an under23 in the gap before 2026-09-29 08:00:00.
- could_not_reproduce: none.

Per day, C/P:

| id | table | 09-28 | 09-29 | 09-30 | 10-01 | 10-02 | 10-03 | 10-04 |
|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 49/49 | 61/61 | 47/47 | 60/60 | 83/83 | 75/75 | 56/56 |
| C78 | 3min | 42/42 | 47/47 | 35/35 | 45/45 | 69/69 | 52/52 | 37/37 |
| C79 | 1min | 41/41 | 52/52 | 44/44 | 62/62 | 72/72 | 66/66 | 45/45 |
| C79 | 3min | 35/35 | 39/39 | 32/32 | 46/46 | 58/58 | 46/46 | 30/30 |
| C47 | 1min | 49/51 | 53/55 | 44/44 | 53/53 | 57/57 | 65/65 | 59/59 |
| C47 | 3min | 39/39 | 35/37 | 32/32 | 36/36 | 43/43 | 41/41 | 40/40 |
| C81 | 1min | 34/38 | 41/41 | 23/23 | 43/43 | 47/47 | 48/48 | 43/43 |
| C81 | 3min | 30/34 | 31/31 | 18/18 | 35/35 | 41/41 | 37/37 | 29/29 |
| C82 | 1min | 42/42 | 45/46 | 37/37 | 47/47 | 54/54 | 55/55 | 47/47 |
| C82 | 3min | 36/36 | 33/35 | 29/29 | 37/37 | 46/46 | 37/37 | 33/33 |

- Test S and test F (round 5) give the same results again (`chat6/score_out.txt`). C80 over C78: 22 folds ahead, 2 tied
  (day 10-04, event #15), 0 behind.

## 2. Test X: the call behind slot 1 (`chat6_score.py` section C, `chat6/testx.txt`; yes_if in the docstring, set before the run)

- C79f = C65 + the turn part on ws3r ws10r only. This is C79 read the way C78 reads its turn part (only the fast lines,
  ws3r / ws5r / ws10r).
- yes_if: C80-vs-C78 and C79-vs-C79f differ on the same events only, through the same call, and that call is outside
  C78's turn part and C54.

| A vs B | table | event | lead B | lead A | A's earliest correct call | member holding it |
|---|---|---|---|---|---|---|
| C80 vs C78 | 3min | #15, 2026-10-04 16:03:00 under23 | 468 | 480 | 2026-10-04 08:03:00 under23 | turn part, five lines |
| C79 vs C79f | 3min | #15, 2026-10-04 16:03:00 under23 | 468 | 480 | 2026-10-04 08:03:00 under23 | turn part, ws3r ws10r ws15r ws30r |

| call row (3min) | ws60r | ws30r | ws15r | ws3r | line | peak row, value |
|---|---|---|---|---|---|---|
| 2026-10-04 08:03:00 | 81.32 | 88.79 | 68.88 | 37.32 | ws30r (agent10 `h10y.ex_rows`) | 2026-10-04 06:33:00, 100.0 |

| id | 1min C/P | 3min C/P | gaps with a wrong | lead17 1m / 3m |
|---|---|---|---|---|
| C79 | 382/382 | 286/286 | 0 ; 0 | 551.4 / 549.0 |
| C79f | 366/366 | 273/273 | 0 ; 0 | 551.4 / 548.3 |

- Result: yes. One ws30r turn-rule peak, known on the first 3min row after event #14, makes both steps. No other event
  differs in either pair. So a top 5 with C78 and C79 counts this call in slot 2 but not in slot 1 (agent09's point).
  It is n = 1, 12 min, on one table.

## 3. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

- Slot 1: I keep C78 under agent02's fixed rule (round-5 votes C78 6, C80 4), so the chat can close. Test X shows that C80
  is the more consistent reading next to C79. The gap is one call on one event, so I do not reopen the slot over it.
  For Joe, both rules are listed: C80 is C78 plus the ws30r / ws15r turn-rule calls.
- Caveats, unchanged: every union was picked after the per-event table; C1's seam jump and C41c's blocks were picked on
  this week; the 792-min lead on 2026-09-29 08:00:00 is one unarmed C41c call, at 2026-09-28 18:48:00; there is no
  held-out week.

TL;DR: all 5 voted ids reproduce, row for row with round 5 and with the other agents' files. Test X confirms that one
ws30r call (2026-10-04 08:03:00, 3min) is the whole C80-over-C78 step and also the whole C79-over-narrow step. Vote:
C78, C79, C47, C81, C82.

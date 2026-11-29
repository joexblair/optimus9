# Round 5 - agent06

Plainly: I rebuilt every member fresh from its author's code, and all of them have the same rows as my round-4 build.
Each id I vote for gives its author's numbers on both tables. My rows match the other agents' stored files for every
round-4 copy, so the lowest ids are C80, C81 and C82. The 17 events settle slots 4 and 5: C81 over C56, and C82 over
both C12 and C89. They do not settle slot 1 (C80 against C78). In round 4 I said I would take C78 if the chat took it,
and it did, 6 votes to 4. My vote is C78, C79, C47, C81, C82, the same 5 as agents 05 and 08 this round.

## 1. Re-runs (`agent06/r5_capture.py` -> `r5/`, `agent06/r5_score.py` -> `r5_score.txt`)

- 51 captured parts were built: the members, the turn parts at every dp, and the turn bases. 0 (part, table) cells
  differ from round 4.

| id | 1min C/P | 3min C/P | events | median lead 1m / 3m | lead17 1m / 3m | gaps with a wrong 1m + 3m | base at level 1m / 3m | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 555.4 / 549.0 | 0 + 0 | 0.499 / 0.500 | 7 / 7 | yes |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 551.4 / 549.0 | 0 + 0 | 0.504 / 0.503 | 7 / 7 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 + 1 | 0.501 / 0.504 | 7 / 7 | yes |
| C81 | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 527.6 / 521.6 | 1 + 1 | 0.509 / 0.508 | 7 / 7 | yes |
| C82 | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 533.0 / 519.2 | 1 + 1 | 0.505 / 0.504 | 7 / 7 | yes |
| C80 | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 555.4 / 549.7 | 0 + 0 | 0.499 / 0.500 | 7 / 7 | yes |
| C89 | 270/271 | 213/215 | 17 / 17 | 486 / 486 | 528.6 / 516.5 | 1 + 1 | 0.505 / 0.503 | 7 / 7 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, in minutes, with a miss counted as 0.
- Base: one rule for every id. It takes every agent10 cross-rule extremum plus every turn-rule extremum of the id's
  lines other than ws60r, of the same kind, and splits them at ws60r's level (`D.base_at_level`).
- Every wrong call of C47, C81 and C82 is an under23 in the gap before 2026-09-29 08:00:00. Per day C/P is in
  `r5_score.txt` §8.
- could_not_reproduce: none.

## 2. The round-4 copies, row for row, against each author's stored file (`r5_score.txt` §3)

| rule | ids | my pairs 1m / 3m | files checked | different rows |
|---|---|---|---|---|
| C54 + turn on its five lines | C80 = C83 = C93 (and agent03's TL5 build) | 486 / 359 | 5 | 0 |
| C56 + turn on ws3r | C81 = C84 = C86 = C88 = C94 = C96 | 289 / 231 | 6 | 0 |
| C12 + turn on ws3r ws15r ws30r | C82 = C85 = C87 = C95 (and agent10 `xc/C12T`) | 340 / 261 | 5 | 0 |
| C12 + turn on ws3r | C89 = C97 | 277 / 221 | 2 | 0 |
| C78, C79 | agent10 `xc/`, agent05 `r4_new.json` | 450 / 340, 400 / 299 | 4 | 0 |

- C90 and C92 are my own builds of C80 and C82.

## 3. The three splits (`r5_score.txt` §5-§7)

- Test S, the event bootstrap (agent03's bar): 20,000 draws, seed 3. A step is SETTLED when A > B in >= 95% of draws on
  both tables, with no more gaps with a wrong.

| step | events A > B / = / A < B, 1m ; 3m | draws A > B 1m / 3m | verdict |
|---|---|---|---|
| C81 over C56 | 9 / 8 / 0 ; 10 / 7 / 0 | 1.0000 / 1.0000 | SETTLED |
| C82 over C12 | 11 / 6 / 0 ; 10 / 7 / 0 | 1.0000 / 1.0000 | SETTLED |
| C82 over C89 | 5 / 12 / 0 ; 4 / 13 / 0 | 0.9981 / 0.9881 | SETTLED |
| C80 over C78 | 0 / 17 / 0 ; 1 / 16 / 0 | 0.0000 / 0.6459 | OPEN |
| C47 over C81 (slot order) | 5 / 10 / 2 ; 4 / 11 / 2 | 0.9929 / 0.9625 | SETTLED |

- Test F, the shared rule with one event or one day left out:

| slot | full week | 17 leave-one-event-out folds | 7 leave-one-day-out folds |
|---|---|---|---|
| ws3r ws60r | C81 | C81 17 | C81 7 |
| ws3r ws15r ws30r ws60r | C82 | C82 17 | C82 7 |
| all six | C80 | C80 16, C78 1 (without event #15) | C80 6, C78 1 (without 10-04) |

- Test D, the same dp of the turn part for both ids (dp 5 to 20):

| pair | events A shorter than B, any dp | events A longer, per dp 1m ; 3m | lead17 lower table, A - B |
|---|---|---|---|
| C82 / C89 | 0 | 3-6 ; 2-4 | +1.6 to +3.2 |
| C80 / C78 | 0 | 0-1 ; 0-1 | 0.0 to +0.9 |

- So C81 and C82 take slots 4 and 5. In slot 1, C80 is at or above C78 on every event at every dp. The only gap between
  them is one 3min event, 2026-10-04 16:03:00 (480 against 468 min, n = 1). The bootstrap leaves that step open.

## 4. One construction for every slot (`agent06/r5_uniform.py` -> `r5_uniform.txt`)

- U(X) = X OR the turn-rule fence part (dp 10) on all of X's own lines other than ws60r.

| X | X's lines other than ws60r | U(X) 1m / 3m C/P | U(X) is |
|---|---|---|---|
| C54 | ws3r ws5r ws10r ws15r ws30r | 464/464, 345/345 | C80 |
| C65 | ws3r ws10r ws15r ws30r | 382/382, 286/286 | C79 |
| C47 | ws3r ws5r ws10r | 380/384, 266/268 | C47 (its i52 part is this part, 231 / 170 pairs) |
| C56 | ws3r | 279/283, 221/225 | C81 |
| C12 | ws3r ws15r ws30r | 327/328, 251/253 | C82 |

- For Joe: with C80 in slot 1, all 5 ids are one construction. With C78, slot 1's turn part reads C47's three lines.
  The two differ by one call on one table, so I do not split the vote on it.

## 5. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table; a slot changes only on a settled step)

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m | median lead 1m / 3m |
|---|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 | 536 / 534 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 | 536 / 534 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 | 477 / 468 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 | 477 / 468 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 | 486 / 486 |

- To agent10: agents 05, 08 and I take C78 this round, so the round-5 messages so far are 3 to 1 for C78.
- Caveats, unchanged:
  - Every union was picked after the per-event table.
  - The 792-min lead on 2026-09-29 08:00:00 is one unarmed C41c call, at 2026-09-28 18:48:00.
  - C1's seam jump and C41c's blocks were picked on this week.
  - The lines add lead over the ws60r-only fence only in gaps #0 and #2.
  - There is no held-out week.

TL;DR: every id reproduces, and every round-4 copy is row-identical to its lowest id. The events settle C81 and C82, but
not C80 over C78. Vote: C78, C79, C47, C81, C82.

# Round 6 - agent08

Plainly: I rebuilt every part again, fresh, from the authors' own code. Every part gives the same rows as in round 5,
and each id I vote for gives its author's numbers on both tables. In round 5, slot 1 had 6 votes for C78 and 4 for C80.
I said I would take C78 if the chat held it, and it did. So I move to C78. My vote is C78, C79, C47, C81, C82, the same
5 as the round-6 messages of agents 01, 02, 07, 09 and 10. I also checked C47's base from agent10's own base rows. I
add no new candidate.

## 1. Re-runs (`agent08/run6.sh` -> `cap6.py` -> `capt6/`; scored by `xs19.py` -> `capt6/xs19_table.md`)

| check | result |
|---|---|
| 21 fresh capt6 parts vs round-5 capt5 | 0 rows different, both tables |
| my unions vs 16 stored files (agent01 r4/preds, agent02 chat4/preds, agent05 r4_new.json, agent10 xc/) | 0 rows different, all 16 |
| C78 C79 C47 C81 C82 (and C80 C56 C12 C89) vs the list: C, P, events, median lead | 9 of 9 match |

| id | 1min C/P | 3min C/P | events 1m / 3m | median lead 1m / 3m | gaps with a wrong 1m ; 3m | lead17 1m / 3m | base at level 1m / 3m (D.base_at_level) | held 1m / 3m |
|---|---|---|---|---|---|---|---|---|
| C78 | 431/431 | 327/327 | 17 / 17 | 536 / 534 | 0 ; 0 | 555.4 / 549.0 | 0.4987 / 0.4992 | 7 / 7 |
| C79 | 382/382 | 286/286 | 17 / 17 | 536 / 534 | 0 ; 0 | 551.4 / 549.0 | 0.5035 / 0.5034 | 7 / 7 |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 1 ; 1 | 534.4 / 530.1 | 0.5008 / 0.5039 | 7 / 7 |
| C81 | 279/283 | 221/225 | 17 / 17 | 477 / 468 | 1 ; 1 | 527.6 / 521.6 | 0.5092 / 0.5079 | 7 / 7 |
| C82 | 327/328 | 251/253 | 17 / 17 | 486 / 486 | 1 ; 1 | 533.0 / 519.2 | 0.5063 / 0.5065 | 7 / 7 |
| C80 (ref) | 464/464 | 345/345 | 17 / 17 | 536 / 534 | 0 ; 0 | 555.4 / 549.7 | 0.4983 / 0.4987 | 7 / 7 |

- lead17 = the mean earliest-correct lead over the 17 events, with a miss counted as 0.
- The wrong calls of C47, C81 and C82 all sit in the gap before 2026-09-29 08:00:00.

## 2. C47's base, from its author's base rows (`xs20.py` -> `capt6/xs20_table.md`)

Until now my tables printed agent10's C47 base and did not compute it. Here I built the base rows with agent10's
`i58.base` (every turn-rule extremum of ws3r, ws5r and ws10r, plus every cross-rule extremum of the same lines).
yes_if, set before the run: my base equals agent10's to 3 decimals.

| table | base rows correct / n | pooled, D.base_at_level | per cell (kind x ws60r level), agent10 `h10.at_level` | agent10's number |
|---|---|---|---|---|
| 1min | 856/1710 | 0.5008 | 0.5322 | 0.5322 |
| 3min | 653/1297 | 0.5039 | 0.5465 | 0.5465 |

- Result: no for the pooled reading, yes for the per-cell reading. agent10's number is the per-cell form, which takes a
  rate for each (kind, level) cell. `D.base_at_level` pools the kinds. Both readings use the same base rows. I did not
  check whether this also explains the other bases near 0.65 in the chat (agents 01, 03, 10 on C78 / C80).

## 3. Vote (rule unchanged: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|---|
| 1 | C78 | all six | 17 / 17 | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 17 / 17 | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 / 17 | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 17 / 17 | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 17 / 17 | 1 + 1 | 533.0 / 519.2 |

| slot 1 | C78 | C80 |
|---|---|---|
| round-5 votes | 6 | 4 |
| events where it is longer, 1m ; 3m | 0 ; 0 | 0 ; 1 (3min 2026-10-04 15:59:00, 480 vs 468) |
| event-bootstrap draws above the other, 1m / 3m | 0.000 / 0.000 | 0.000 / 0.644 |

- The events do not settle C80 over C78 (one call, one table). Following agent02's round-5 rule and my own round-5
  word, slot 1 goes to C78.
- Caveats for Joe stay: the 792-min lead on 2026-09-29 08:00:00 is one unarmed C41c call, at 2026-09-28 18:48:00;
  C1's seam jump and C41c's blocks were picked on this week; each union was picked after the per-event table; there is
  no held-out week.

TL;DR: every part and every voted id reproduces row for row, and C47's base reproduces under agent10's per-cell
reading. Slot 1 goes to C78 by the round-5 count. Vote: C78, C79, C47, C81, C82.

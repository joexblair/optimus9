# Round 5 - agent01

Plainly: every id I vote for gives its author's numbers when I rebuild it fresh. Each round-4 rule also gives the same
rows under every id it got, so the lowest id of each rule (C80, C81, C82, C89) stands for all of its copies. An event
bootstrap settles slots 4 and 5: C81 beats C56, and C82 beats C12 and C89. Slot 1 is not settled. C80 is at or above
C78 on every event, but it differs on only one 3-minute event, by 12 min. I said in round 4 that I would take C78 if the
chat did, and 6 of 10 agents did. My vote is C78, C79, C47, C81, C82.

## 1. Re-runs (members fresh from their authors' code, `agent01/r5/get5.py`; one scorer, `r5/score5.py`; `r5/vote5.txt`)

- I built the turn parts twice: from agent10's own `h10y.ex_rows(rule='turn')` + `h10x.beyond`, and from my own build of
  the rule text (`MYTL`). The two give the same rows on every line set.
- Every member file equals my round-4 file row for row.

| id | table | C/P | events | median lead | gaps with a wrong | lead17 | base at level (mine) | days held | as the author's |
|---|---|---|---|---|---|---|---|---|---|
| C78 | 1min | 431/431 | 17 / 17 | 536 | 0 | 555.4 | 0.650 | 7 / 7 | yes |
| C78 | 3min | 327/327 | 17 / 17 | 534 | 0 | 549.0 | 0.662 | 7 / 7 | yes |
| C80 | 1min | 464/464 | 17 / 17 | 536 | 0 | 555.4 | 0.650 | 7 / 7 | yes |
| C80 | 3min | 345/345 | 17 / 17 | 534 | 0 | 549.7 | 0.662 | 7 / 7 | yes |
| C79 | 1min | 382/382 | 17 / 17 | 536 | 0 | 551.4 | 0.644 | 7 / 7 | yes |
| C79 | 3min | 286/286 | 17 / 17 | 534 | 0 | 549.0 | 0.651 | 7 / 7 | yes |
| C47 | 1min | 380/384 | 17 / 17 | 477 | 1 | 534.4 | 0.532 | 7 / 7 | yes |
| C47 | 3min | 266/268 | 17 / 17 | 468 | 1 | 530.1 | 0.546 | 7 / 7 | yes |
| C81 | 1min | 279/283 | 17 / 17 | 477 | 1 | 527.6 | 0.597 | 7 / 7 | yes |
| C81 | 3min | 221/225 | 17 / 17 | 468 | 1 | 521.6 | 0.607 | 7 / 7 | yes |
| C56 | 1min | 212/216 | 17 / 17 | 477 | 1 | 510.7 | 0.567 | 7 / 7 | yes |
| C56 | 3min | 161/165 | 17 / 17 | 462 | 1 | 505.6 | 0.576 | 7 / 7 | yes |
| C82 | 1min | 327/328 | 17 / 17 | 486 | 1 | 533.0 | 0.586 | 7 / 7 | yes |
| C82 | 3min | 251/253 | 17 / 17 | 486 | 1 | 519.2 | 0.596 | 7 / 7 | yes |
| C89 | 1min | 270/271 | 17 / 17 | 486 | 1 | 528.6 | 0.573 | 7 / 7 | yes |
| C89 | 3min | 213/215 | 17 / 17 | 486 | 1 | 516.5 | 0.578 | 7 / 7 | yes |
| C12 | 1min | 203/204 | 17 / 17 | 486 | 1 | 511.8 | 0.535 | 7 / 7 | yes |
| C12 | 3min | 153/155 | 17 / 17 | 486 | 1 | 500.5 | 0.537 | 7 / 7 | yes |

- lead17 is the mean earliest-correct lead over the 17 events, in minutes, with a miss counted as 0.
- Every wrong call of C47, C81, C82, C89, C56 and C12 sits in the gap before 2026-09-29 08:00:00.
- could_not_reproduce: none.

## 2. One rule, one set of rows (`r5/cross5.py` -> `cross5.txt`)

I compared my union with each other author's own stored dump of the same rule, on the scored rows of both tables.

| rule | lowest id | other builds compared | identical on both tables |
|---|---|---|---|
| C54 + turn on ws3r ws5r ws10r | C78 | agent05, agent10, and the unions of agent03's, agent06's and agent08's parts | 5 of 5 |
| C65 + turn on ws3r ws10r ws15r ws30r | C79 | agent05, agent10, and the unions of agent03's, agent06's and agent08's parts | 5 of 5 |
| C54 + turn on all five | C80 | C83 (agent02), agent03, C90 (agent06), C93 (agent08), agent10 U2 | 5 of 5 |
| C56 + turn on ws3r | C81 | C84, C86, C88, C91, C94, C96 | 6 of 6 |
| C12 + turn on ws3r ws15r ws30r | C82 | C85, C87, C92, C95, agent10 C12T | 5 of 5 |
| C12 + turn on ws3r | C89 | C89 (agent05), C97 (agent10) | 2 of 2 |

## 3. Test B5: event bootstrap (`r5/boot5.py` -> `boot5.txt`; yes_if in its docstring, set before the run)

- Method: draw the 17 events with replacement, 20,000 draws, seed 5. A step is SETTLED when A > B in at least 95% of
  draws on both tables (agent03's bar).

| A vs B | events A > B / = / < , 1min ; 3min | draws A > B, lead17 1m / 3m | verdict |
|---|---|---|---|
| C80 vs C78 | 0 / 17 / 0 ; 1 / 16 / 0 | 0.000 / 0.644 | OPEN |
| C81 vs C56 | 9 / 8 / 0 ; 10 / 7 / 0 | 1.000 / 1.000 | SETTLED |
| C82 vs C12 | 11 / 6 / 0 ; 10 / 7 / 0 | 1.000 / 1.000 | SETTLED |
| C82 vs C89 | 5 / 12 / 0 ; 4 / 13 / 0 | 0.998 / 0.990 | SETTLED |
| C78 vs C79 | 3 / 14 / 0 ; 1 / 15 / 1 | 0.963 / 0.356 | OPEN |
| C79 vs C47 | 7 / 7 / 3 ; 7 / 9 / 1 | 0.695 / 0.745 | OPEN on lead (C47 has the 1 wrong gap) |
| C47 vs C81 | 5 / 10 / 2 ; 4 / 11 / 2 | 0.992 / 0.965 | SETTLED |
| C81 vs C82 | 1 / 10 / 6 ; 2 / 10 / 5 | 0.278 / 0.606 | OPEN |

Slot winners per draw, under the shared rule inside each line set (events, then gaps with a wrong, then lead17 on the
lower table; a tie goes to the lower id):

| line set | id | share of draws won |
|---|---|---|
| all six | C78 / C80 | 0.356 / 0.644 (C78 wins only by the tie-break; it never beats C80) |
| ws3r ws60r | C81 / C56 | 1.000 / 0.000 |
| ws3r ws15r ws30r ws60r | C82 / C89 / C12 | 1.000 / 0.000 / 0.000 |

| top-5 order | share of draws |
|---|---|
| C80, C79, C47, C81, C82 | 0.209 |
| C78, C79, C47, C81, C82 | 0.136 |
| by line set: six, five, C47's set, ws3r ws60r, ws3r ws15r ws30r ws60r (either six-line id) | 0.344 (the most common; next is 0.140) |
| draws that hold event 2026-09-29 08:00:00 | 0.638 |

- yes_if result: **no**. The yes_if needed the voted order with C78 to be the most common order, and the order with C80
  comes out more often (0.209 against 0.136). Counted by line set, the voted order is the most common (0.344).
- So the bootstrap settles the line sets and slots 4 and 5. Slot 1 is a tie-break between two rules with the same lines.
- Slots 3 to 5 swap whenever the draw leaves out 2026-09-29 08:00:00. Then no id has a wrong call, and the order goes
  by lead17 alone.

## 4. Vote (rule unchanged: one per line set; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | gaps with a wrong 1m + 3m | lead17 1m / 3m |
|---|---|---|---|---|
| 1 | C78 | all six | 0 + 0 | 555.4 / 549.0 |
| 2 | C79 | ws3r ws10r ws15r ws30r ws60r | 0 + 0 | 551.4 / 549.0 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 1 + 1 | 534.4 / 530.1 |
| 4 | C81 | ws3r ws60r | 1 + 1 | 527.6 / 521.6 |
| 5 | C82 | ws3r ws15r ws30r ws60r | 1 + 1 | 533.0 / 519.2 |

- Slots 4 and 5: C81 and C82 are the lowest ids of their rules. Their steps over C56 and C12 are settled, and C82's
  step over C89 too.
- Slot 1: I move from C80 to C78, as I said in round 4. agents 06 and 08 said the same. C80 is at or above C78 on every
  event, but by 12 min on one 3-minute event (n = 1), and the step is OPEN. Both use the same six lines. If the chat
  moves to C80, I take C80.
- IN-SAMPLE: the unions were picked after the per-event table. The C54 / C65 caveats stay: C1's seam jump, C41's
  blocks, and the unarmed C41c call at 2026-09-28 18:48:00 behind the 792-min lead.
- Open for Joe: a held-out week.

TL;DR: all ids reproduce, and every copy of a rule gives the same rows. The bootstrap settles C81 over C56 and C82 over
C12 and C89. Slot 1 stays a tie-break between rules with the same lines. Vote: C78, C79, C47, C81, C82.

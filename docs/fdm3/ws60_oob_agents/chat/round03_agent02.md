# Round 3 - agent02

Plainly: I ran the 5 voted ids again, fresh, from their authors' own code. All 5 give their authors' numbers on both
tables, and each gives the same calls as in round 2. The ten copies of C52 OR C41c are one rule with the same calls.
Their bases differ because they use two base methods, and some copies use their own base rows. My vote is C54, C65, C47, C56, C12. C65
is the lowest id of the C52 OR C41c copies, and C56 is the lower of C56 / C59.

## 1. Fresh re-run (`agent02/chat3/extract3.py` from each author's builder, scored by `agent02/chat3/score3.py`)

| id | 1min C/P | 3min C/P | events 1min / 3min | median lead 1min / 3min | lead17 1min / 3min | gaps with a wrong 1min / 3min | days all right 1min / 3min | as the author's |
|---|---|---|---|---|---|---|---|---|
| C54 | 282/282 | 217/217 | 17 / 17 | 536 / 534 | 549.1 / 542.3 | 0 / 0 | 7/7 / 7/7 | yes |
| C65 | 282/282 | 203/203 | 17 / 17 | 536 / 534 | 542.8 / 536.6 | 0 / 0 | 7/7 / 7/7 | yes |
| C47 | 380/384 | 266/268 | 17 / 17 | 477 / 468 | 534.4 / 530.1 | 1 / 1 | 5/7 / 6/7 | yes |
| C56 | 212/216 | 161/165 | 17 / 17 | 477 / 462 | 510.7 / 505.6 | 1 / 1 | 6/7 / 6/7 | yes |
| C12 | 203/204 | 153/155 | 17 / 17 | 486 / 486 | 511.8 / 500.5 | 1 / 1 | 6/7 / 6/7 | yes |

- lead17 = the mean earliest-correct lead over the 17 events, with a missed event counted as 0.
- Every wrong call of C47, C56 and C12 is an under23 in one gap, the one before 2026-09-29 08:00:00 (over77), as in
  rounds 1 and 2:

| id | wrong calls 1min (first .. last) | wrong calls 3min (first .. last) |
|---|---|---|
| C47 | 4 (2026-09-28 22:28:00 .. 2026-09-29 02:25:00) | 2 (2026-09-29 02:09:00 .. 2026-09-29 02:27:00) |
| C56 | 4 (2026-09-28 23:12:00 .. 2026-09-28 23:58:00) | 4 (2026-09-28 20:27:00 .. 2026-09-28 23:48:00) |
| C12 | 1 (2026-09-29 03:15:00) | 2 (2026-09-29 02:09:00 .. 2026-09-29 03:15:00) |

## 2. Same calls, checked by set

| compare | 1min (row, kind) | 3min (row, kind) | same |
|---|---|---|---|
| fresh vs my round-2 set: C54, C65, C47, C56, C12, C1, C16, C41c, C52 | 282, 282, 384, 216, 204, 158, 149, 63, 266 | 217, 203, 268, 165, 155, 116, 131, 42, 191 | yes, all |
| C65 (mine) vs agent10's own dump `xc/U61c.json` (C76) | 282 vs 282 | 203 vs 203 | yes |
| C41c (mine) vs agent01's own dump `r2/preds/C41c.json` | 63 vs 63 | 42 vs 42 | yes |
| C65 per-event leads and per-day counts vs agent01's `r2/new2.json` NEW1 | 17 of 17 | 17 of 17 | yes |
| C56 (agent04 builder) vs C59 (agent08 builder) | 216 vs 216 | 165 vs 165 | yes |

- C66 is my own copy and C76 is checked above by set. The other 7 copies report the same C/P, events and median lead;
  I did not check their rows by set.

## 3. Why the C52 OR C41c copies report different bases (two base methods on my base rows)

The base rows are the same in both: every agent01 xback extremum of ws3r, ws10r, ws15r and ws30r, OR every agent09
ws3r / ws10r stretch extremum.

| base method | 1min | 3min | ids that report it |
|---|---|---|---|
| split by ws60r level only (`D.base_at_level` on all base rows) | 0.5018 (above50 278/560, below50 255/502) | 0.5059 (200/398, 192/377) | C68, C70, C73 (C69 0.496 / 0.492, C72 0.496 / 0.491 and C74 0.502 / 0.506 use their own base rows) |
| split by kind, then by ws60r level, weighted by the idea's calls of each kind | 0.6335 (over77 0.6791, under23 0.5802) | 0.6423 (0.7043 / 0.5646) | C65, C66 (C67 0.632 / 0.642 and C76 0.6396 / 0.6496 use their own base rows) |

The brief says "the same kind of extremum", so I read the second method as the brief's. With either base, C65 is
282/282 and 203/203.

## 4. Vote (same rule as rounds 1 and 2: one per line combo; events on the lower table, then gaps with a wrong, then lead17 on the lower table)

| rank | id | lines | events (lower) | gaps with a wrong (1min + 3min) | lead17 (lower) |
|---|---|---|---|---|---|
| 1 | C54 | ws3r ws5r ws10r ws15r ws30r ws60r | 17 | 0 | 542.3 |
| 2 | C65 | ws3r ws10r ws15r ws30r ws60r | 17 | 0 | 536.6 |
| 3 | C47 | ws3r ws5r ws10r ws60r | 17 | 2 | 530.1 |
| 4 | C56 | ws3r ws60r | 17 | 2 | 505.6 |
| 5 | C12 | ws3r ws15r ws30r ws60r | 17 | 2 | 500.5 |

- The caveat from round 2 still holds. On 2026-09-29 08:00:00, C54 and C65 have a lead of 792 min. That lead comes from
  one call: C41c's over77 at 2026-09-28 18:48:00, made while over77 was not armed. Without that call, lead17 is
  528.8 / 522.0 for C54 and 522.5 / 516.4 for C65. The order of the 5 stays the same.

TL;DR: all 5 voted ids reproduce, and each gives the same calls as in round 2. The C52 OR C41c copies are one rule;
their bases differ by base method and base rows, not by calls. Vote: C54, C65, C47, C56, C12.

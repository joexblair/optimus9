# ws60r-to-oob research - PARKED 2026-11-29 (handover)

Plainly: Joe parked this research on 2026-11-29 after the held-out test. His note says the 50-crossed rule belongs to
the lines that move ws60r, not to ws60r. Every number in this folder was built with that rule on ws60r. So the events
it scores (17 per table in 09-28 .. 10-04, 51 in 09-03 .. 09-27) are not his ws60r-to-oob. Start here when it is
picked up.

## 1. His note (verbatim, 2026-11-29)

> *"the 50-crossed rule belonged to the lines that move ws60r, not ws60r itself.  that's on me for being unclear"*

> *"we're not going to work on the agents output now - I've learnt what I need for the next stage of fdm3's
> development.  bank everything you have and add my above note re ws60r.   prep the docs so that we can pick this up
> at a later stage"*

## 2. What his note changes - MY READING, not yet ruled by him

| item | as built (every number in this folder) | his note |
|---|---|---|
| a ws60r-to-oob | ws60r crosses over 77 / under 23 AND has crossed 50 since its last cross of the same kind (`D.events(d)`, the default) | every cross of ws60r over 77 / under 23 (`D.events(d, 'every-cross')`) |
| events, 09-28 .. 10-04 | 17 per table (9 over77, 8 under23) | 72 on the 1-minute table, 56 on the 3-minute |
| events, 09-03 02:00 .. 09-27 | 51 per table (28 over77, 23 under23) | 256 on the 1-minute table, 171 on the 3-minute |
| the 50-crossed rule | on ws60r | on the lines that move ws60r: ws3r, ws5r, ws10r, ws15r, ws30r |

- My reading of "the lines that move ws60r": the five lines of his brief, part 4 (BRIEF.md section A). A line that
  has crossed under 50 must find a trough; a line that has crossed over 50 must find a peak; each peak and each trough
  is a new extremum.
- Not checked yet: which of the five voted rules already apply that 50 rule to the five lines. The rule text is in
  RESULT.md section 2.
- The code default has NOT moved. `data.py` `events()` still defaults to `'50-crossed'`. Moving it to
  `'every-cross'` changes every count in this folder, so that move is Joe's to make when he picks this up.
- His 09-03 example: ws60r crosses over 77 at 2026-09-03 15:00:00 (67.79 -> 78.00), after crossing under 77 at
  10:00:00. The rule as built does not count that cross. Under his note, it is a ws60r-to-oob.

## 3. Where it stood when parked (all on the 50-crossed ws60r events)

| id | table | 09-28 .. 10-04 correct / calls | events predicted | 09-03 .. 09-27 correct / calls | events predicted | gaps with a wrong call |
|---|---|---|---|---|---|---|
| C78 | 1-minute | 431 / 431 | 17 / 17 | 1,297 / 1,525 (85.0%) | 49 / 51 | 25 |
| C78 | 3-minute | 327 / 327 | 17 / 17 | 942 / 1,099 (85.7%) | 49 / 51 | 22 |
| C79 | 1-minute | 382 / 382 | 17 / 17 | 1,174 / 1,396 (84.1%) | 49 / 51 | 25 |
| C79 | 3-minute | 286 / 286 | 17 / 17 | 849 / 998 (85.1%) | 49 / 51 | 22 |
| C47 | 1-minute | 380 / 384 | 17 / 17 | 1,128 / 1,288 (87.6%) | 50 / 51 | 9 |
| C47 | 3-minute | 266 / 268 | 17 / 17 | 807 / 922 (87.5%) | 50 / 51 | 9 |
| C81 | 1-minute | 279 / 283 | 17 / 17 | 805 / 912 (88.3%) | 48 / 51 | 11 |
| C81 | 3-minute | 221 / 225 | 17 / 17 | 628 / 716 (87.7%) | 48 / 51 | 12 |
| C82 | 1-minute | 327 / 328 | 17 / 17 | 923 / 1,081 (85.4%) | 50 / 51 | 11 |
| C82 | 3-minute | 251 / 253 | 17 / 17 | 689 / 812 (84.9%) | 50 / 51 | 12 |
| opposite of the last event | 1-minute | 8,794 / 9,728 | 15 / 17 | 29,511 / 34,740 (84.9%) | 44 / 51 | 6 |
| opposite of the last event | 3-minute | 2,932 / 3,243 | 15 / 17 | 9,837 / 11,580 (84.9%) | 44 / 51 | 6 |

- Source: `holdout/holdout_out.md` (written by `holdout/holdout.py`).
- The five: C78, C79, C47, C81, C82. All 10 agents voted for them, in that order, in chat round 6. The rule text is in
  RESULT.md section 2.
- "Opposite of the last event" is the order control: every row calls the opposite kind of the last ws60r-to-oob.

Where the wrong calls on 09-03 .. 09-27 fall (`holdout/wrong_calls.py`, 1-minute table):

| id | wrong calls | the same kind came again | ws60r crossed the called level first, not counted | no cross of the called level before the next event |
|---|---|---|---|---|
| C78 | 228 | 160 | 40 | 28 |
| C79 | 222 | 154 | 40 | 28 |
| C47 | 160 | 111 | 0 | 49 |
| C81 | 107 | 85 | 0 | 22 |
| C82 | 158 | 121 | 0 | 37 |

- The middle column is the cross his note puts back: a ws60r cross the 50-crossed rule did not count.
- The 3-minute split is in `holdout/wrong_calls_3min.txt`.

The seam jump (HIS 1129, BRIEF.md READ FIRST item 4), on the emerging 5 s ws60r, 09-28 .. 10-04:

| ws60r 5 s steps | count | median size | largest |
|---|---|---|---|
| on the 60-min seam | 168 | 6.32 r points | 16.67 |
| off the seam | 120,792 | 0.027 r points | 14.86 |

| events | first pass the level on the 60-min seam bar |
|---|---|
| 50-crossed rule, per table | 11 of 17 |
| every cross, 1-minute table | 17 of 72 |
| every cross, 3-minute table | 17 of 56 |

## 4. Open points when parked

| point | where |
|---|---|
| his note: the event rule moves to every cross; the 50-crossed rule moves to the five lines | section 2 above |
| slot 1: C78, or C80 (the lower lines' turn rule on all five lines) | RESULT.md 5.1 |
| the base-rate reading: pooled over troughs and peaks, or split by kind as well as ws60r's level | RESULT.md 5.3 |
| C82: its 10-minute seam hold is 3 rows on the 3-minute table (9 min); 4 rows gives 250 / 251 | RESULT.md 5.4 |

## 5. The data

| table | rows | span | columns |
|---|---|---|---|
| `pk_optimizer.fdm3_r_1min` | 46,079 | 2026-09-03 00:00:00 .. 2026-10-04 23:58:00 | date, ts_ms, ts_utc, read_utc, r_cfg, r_read, ws3r, ws5r, ws10r, ws15r, ws20r, ws30r, ws45r, ws60r, ws90r, ws120r, ws240r |
| `pk_optimizer.fdm3_r_3min` | 22,080 | 2026-08-20 00:00:00 .. 2026-10-04 23:57:00 - his 1201 *"add 08-20 to 09-02 (fuill days) to fdm3_r_3min db table"*: 6,720 rows added (480 a day), the 15,360 before unchanged | the same |
| `pk_optimizer.fdm3_r_8min` | 5,760 | 2026-09-03 00:00:00 .. 2026-10-04 23:52:00 | the same |

- Every value is the grey r line (r 6,6,9, read closed_prev_30s). A row labelled T reads T + 55 s.
- Key (ts_ms, r_cfg, r_read). Written by `docs/fdm3/fdm3_r_dump.py`.
- Checked against the pages: 0 off on all three tables. The 1201 3-minute extension: 0 of 154,560 off on 8796 (ws20..ws240) and 0 of 88,320 off on 8793 (ws3..ws15). `fdm3_r_dump.py [table ...]` writes only the tables named, and refuses when a stored row would change.
  - ws20r and up against 8796's row labelled at the mark.
  - ws3r, ws5r, ws10r and ws15r against 8793's row labelled mark + 30 s.

## 6. Files

| file | what |
|---|---|
| `BRIEF.md` | the brief every agent got: his brief verbatim, his answers, the data, the house rules, the READ FIRST changes |
| `data.py` | the read-only loader: `load`, `events`, `level`, `base_at_level`, `seam_in_row`, `minutes_since_seam` |
| `agentNN/` | each agent's ideas (`ideaNN.py`), `ledger.jsonl` (one line per idea, yes / no), `notes.md`, chat-round work |
| `chat/`, `chat.md` | every chat message, rounds 1 .. 6 |
| `scribe/` | the rebuild of the five from the rule text (`mine.py`), the scorer, `run.py` -> `results.json`, `gen_result.py` -> `RESULT.md` |
| `RESULT.md` | the vote, the rules in data terms, the rebuild, the open points |
| `holdout/holdout.py` -> `holdout_out.md`, `holdout.json` | the five on 09-03 .. 09-27 |
| `holdout/wrong_calls.py` -> `wrong_calls_1min.txt`, `wrong_calls_3min.txt` | every wrong call on 09-03 .. 09-27, by gap |
| `workflow_wf_a89a7c97-b81.js` | the workflow script that ran the 10 agents (isolation sittings, then chat rounds, then the scribe) |

Re-running, from `/home/joe/thecodes`:

```
python3 docs/fdm3/ws60_oob_agents/holdout/holdout.py
python3 docs/fdm3/ws60_oob_agents/holdout/wrong_calls.py 1min
python3 docs/fdm3/ws60_oob_agents/holdout/wrong_calls.py 3min
```

- The `*.pkl` and `*.npz` files are loads of the DB tables. They are not committed; each script reloads from the DB.

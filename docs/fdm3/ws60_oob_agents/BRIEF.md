# The ws60r-to-oob research - the brief every agent gets (HIS 1129)

Every agent gets this same brief. Part A is Joe's brief, word for word. Part B is his answers. Part C is the data, and
Part D is the house rules that every agent follows.

> **PARKED 2026-11-29 - read HANDOVER.md first.** HIS NOTE 1129: *"the 50-crossed rule belonged to the lines that move ws60r, not ws60r itself.  that's on me for being unclear"*. Item 1 below put the rule on ws60r; every number in this folder was built that way.

## READ FIRST - HIS 1129 CHANGES (items 1-3 made during the first sitting, *"yes thanks, apply the changes.  add and continue"*; item 4 during the second)

1. **A ws60r-to-oob now counts only when ws60r has crossed 50 since the last cross of the same kind.**
   - An over77 needs ws60r to have been under 50 since the last over77.
   - An under23 needs ws60r to have been over 50 since the last under23.
   - The first cross of each kind counts.
   - `D.events(d)` now returns these: 17 on each table (9 over77, 8 under23).
   - Before the change it returned every cross (72 on the 1-minute table, 56 on the 3-minute). That list is still
     there as `D.events(d, 'every-cross')`, for reference only.
   - Why: the grey r line is the emerging read, so ws60r crosses 77, goes back and crosses again inside one hour. 52 of
     the 72 crosses on the 1-minute table go back across inside the same 60-min bar.
2. **The base rate is taken at ws60r's own level.**
   - From rows where ws60r is above 50, the next ws60r-to-oob was over77 more often than from rows below 50: 63.8% of
     5,090 rows against 46.1% of 4,870 (every-cross count, 1-minute table).
   - So an idea's base rate is the same kind of extremum without the idea's condition, split by ws60r above / below
     50 at the row where each prediction is known, and weighted by how many of the idea's own predictions sit above /
     below 50.
   - `D.base_at_level(d, base_rows, base_ok, idea_rows)` returns that rate and the counts at each level.
3. **What this means for your ledger.**
   - Ledger entries written before the change were scored on every cross. Their "events" field shows it: 72 / 56
     there, 17 / 17 from now on.
   - Keep those entries; they are results.
   - Every new entry uses the new rules and carries `"events_rule": "50-crossed"`.
   - Any idea you put in your top 5 must be re-run on the new rules first, with the numbers from that re-run.
4. **The seam jump - HIS 1129, to be shared with every agent.**
   - HIS WORDS (verbatim): *"there's a seam jump  trick that I've recently learnt: at a seam-jump, for any line and any
     seam, the 5-10 minutes after a seam show the true intent of the line. / -because the emerging value's collection
     "restarts" at a seam, the line values move faster while the line settles.  watching the direction of a post-jump
     line will hint at the actual intent of a line's direction"* / *"so yes - that should be shared"*.
   - The seam is a line's own TF bar seam, on the midnight grid. ws3r has a seam every 3 minutes from midnight, ws5r
     every 5, ws10r every 10, ws15r every 15, ws30r every 30 and ws60r every 60 (hh:00:00).
   - Measured on the 5 s emerging ws60r, which is not in the tables (09-28 .. 10-04):

| ws60r 5 s steps | count | median size | largest |
|---|---|---|---|
| on the 60-min seam | 168 | 6.32 r points | 16.67 |
| off the seam | 120,792 | 0.027 r points | 14.86 |

   - 11 of the 17 ws60r-to-oob events first pass the level ON the 60-min seam bar. The step there is 7.88 to 16.67 r
     points, from a previous bar close of 67.51 .. 76.09 (over77) or 24.09 .. 38.29 (under23).
   - The other 6 drift across off the seam, with a 5 s step of 0.14 to 0.69 from 76.63 .. 76.81 / 23.08 .. 23.53.
   - Helpers:
     - `D.seam_in_row(d, tf_min)` -> True where a seam of that TF falls between the previous row's read and this row's;
     - `D.minutes_since_seam(d, tf_min)` -> minutes from that TF's last seam to the row's read.
     A 1-minute row labelled hh:00 reads hh:00:55, 0.92 minutes after the ws60 seam. On the 3-minute table every row
     holds a ws3 seam.

## A. HIS BRIEF (verbatim)

1) there is a graph: time on x, 0-100 on y. six lines oscillate on the graph

2) the lines impact each other.  one cause of the impact is the depth of a line, or of multiple line's, last peak or
trough. there may be other causes to discover

3) the context: an `ws60r-to-oob` event is created when ws60r crosses over 77 or crosses under 23

4) the task:
-out of the ws3r, ws5r, ws10r, ws15r, or ws30r peaks or troughs, find the earliest time when an `ws60r-to-oob` event
becomes predictable (based on the other lines on the graph)
-the peak and trough are the extremum for that line. the lines are jagged, so a 2 hour lookback is needed to find the
actual extremum.
--if a line has crossed under the 50 midpoint, it must find a trough.  if it crosses over 50, the line must find a peak.
--there is new extremum created for each peak and trough
--if the ws60r-to-oob crosses over 77, the predicting event will be a trough.  for a cross under 23, the prediction will
come from a peak

5) the goal:
find the top 5 combos of lines, or a single line, that are/is statisically most reliable to predict ws60r-to-oob, and
most reliable to predict from the greatest distance.

for each agent:
-consider the data in isolation. test one idea. store the result as yes or no
-repeat 100 times

at loop 101, the agents will bring their learnings together in a chat, and continue working until they have shared
result

start with the data from  09-28 to 10-04 full days

## B. HIS ANSWERS 1129

- the data: *"use the lines that you've dropped in the db tables.  add ws3r"* and *"3 minute and 1 minute"*. Each idea
  is tested on BOTH the 1-minute table and the 3-minute table, and both results are reported.
- the window: *"Extend to 10-04 23:57"*. The tables now run to the end of the tape: 10-04 23:58 on the 1-minute table and
  10-04 23:57 on the 3-minute table.
- his note: *"add a note that the general positioning of lines in the x axis, indivdually and with respect to the other
  lines, could have an impact on prediction"*
- 100 ideas per agent is kept.

## C. THE DATA

- The six lines are ws3r, ws5r, ws10r, ws15r, ws30r and ws60r. Read them only through
  `/home/joe/thecodes/docs/fdm3/ws60_oob_agents/data.py`:
  ```python
  import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
  import data as D
  d = D.load('1min')        # or D.load('3min')
  ev = D.events(d)          # every ws60r-to-oob in the window
  ```
  - `d['ws3r']` ... `d['ws60r']` are float arrays.
  - `d['ts_utc']` is 'YYYY-MM-DD HH:MM:SS' and `d['date']` is mm-dd.
  - `d['in_window']` is True from 2026-09-28 00:00:00 onwards.
- The tables also hold ws20r, ws45r, ws90r, ws120r and ws240r. Those lines are not on his graph, so never read them.
- Rows start at 2026-09-27 22:00:00. The 2 hours before the window are there for the 2 hour lookback only. Events and
  predictions count only inside the window.
- The r is r 6,6,9 (K 6, RSI 6, stoch 9), read as the pages' grey r line (closed_prev_30s). Each value equals what
  fdm3-oracle (8793) and fdm3-htf-oracle (8796) print, 0 off.
  - A row labelled T is known at T + 55 s.
  - Every row has the same offset, so a lead time is simply the event's ts_utc minus the prediction's ts_utc.
- The ws60r-to-oob events (from `D.events`) are counted at the table's own rows:
  - a cross over 77 = the previous row is <= 77 and this row is > 77;
  - a cross under 23 = the previous row is >= 23 and this row is < 23.
  - HIS 1129 change: a cross counts only when ws60r has crossed 50 since the last cross of the same kind (READ FIRST,
    item 1).

| table | rows in the window | first row | last row | over77 | under23 | every cross (before the change) |
|---|---|---|---|---|---|---|
| 1-minute (`fdm3_r_1min`) | 10,079 | 2026-09-28 00:00:00 | 2026-10-04 23:58:00 | 9 | 8 | 31 + 41 = 72 |
| 3-minute (`fdm3_r_3min`) | 3,360 | 2026-09-28 00:00:00 | 2026-10-04 23:57:00 | 9 | 8 | 24 + 32 = 56 |

## D. HOUSE RULES (Joe's standing rules, for every agent)

1. **Read only.**
   - Never write to the database. Never create, alter or drop a table.
   - Never stop, start or touch a page or a service (8793, 8796, ...).
   - Write files only in your own folder `agentNN/`. In the chat, also write your own message file in `chat/`.
2. **Causal.**
   - A prediction made at row T may use only rows at or before T.
   - A peak or trough counts from the row where it can be KNOWN from rows at or before that row, not from the row it
     sits on. Every idea states its own rule for when the extremum is known.
   - Joe asked for "the earliest time when a ws60r-to-oob event becomes predictable", so the lead time is measured from
     the row where the prediction is known.
3. **His words.**
   - Use his words: peak, trough, extremum, ws60r-to-oob, cross over / under 50, over 77, under 23.
   - Describe every rule in data terms (line, threshold, cross, depth, lookback), never as a trading story.
   - Do not invent a name for a mechanic.
4. **His rules from the brief are fixed:**
   - a trough predicts an over77, and a peak predicts an under23;
   - a line that crossed under 50 finds a trough, and one that crossed over 50 finds a peak;
   - a new extremum for each peak and each trough;
   - a 2 hour lookback to find the extremum.
   How an idea reads those words is part of the idea, so state it.
5. **No caps.** Add no horizon, window, cap or cut-off that the brief does not give. If an idea needs one (for example,
   "the prediction lasts until the next ws60r-to-oob"), it is part of the idea and is stated in it.
6. **Numbers with their counts.**
   - Every rate is printed with its counts (correct / predictions, events predicted / events).
   - Print the base rate beside it: the same kind of extremum without the idea's condition, taken at ws60r's own level
     (above / below 50 at the row where the prediction is known; `D.base_at_level`, READ FIRST item 2).
   - Print it per day (09-28 .. 10-04) as well as overall, because a day is the unit, not a bar.
   - Print it on the 1-minute and the 3-minute table.
   - Timestamps are 'YYYY-MM-DD HH:MM:SS'.
7. **Yes or no is set before the run.** Each ledger entry states its `yes_if` before the test runs, and the result is
   that test's literal outcome. A no is a result: keep it.
8. **No invented explanations.** Report what the numbers show. "Unknown" is a valid finding.

## E. THE LEDGER (one JSON object per line in `agentNN/ledger.jsonl`, one per idea)

```
{"n": 1, "idea": "<one sentence>", "lines": ["ws15r"], "extremum_rule": "<how the peak / trough is found and when it is known>",
 "condition": "<the prediction rule>", "yes_if": "<set before the run>", "events_rule": "50-crossed",
 "base": {"1min": {..., "at_level": {"above50": [correct, predictions], "below50": [correct, predictions]}}, "3min": {...}},
 "1min": {"events": 17, "events_predicted": 0, "predictions": 0, "correct": 0, "median_lead_min": null,
          "per_day": {"09-28": [correct, predictions], ...}},
 "3min": {...}, "result": "yes" | "no", "script": "agentNN/<file>.py", "learned": "<one line>"}
```

Keep `agentNN/notes.md` as running notes of what you have learned, with numbers. It is your memory between sittings.

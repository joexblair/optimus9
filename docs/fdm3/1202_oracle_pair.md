# fdm3-oracle + fdm3-htf-oracle — the cell lines and the paired view (his 1129, 1201, 1202)

GOAL: one place that says what every line of a ws{TF} cell prints, what the DIV buttons do, how the two pages move
together, and every knob behind them — the ones with a name in the code and the ones the code applies without a name.

**Plainly:** the machine is the pair of pages 8793 (fdm3-oracle, 30 s rows) and 8796 (fdm3-htf-oracle, 1-minute rows),
banked 2026-12-02 at his *"bank it and make this the machine"*. Each cell prints six lines; two of them
(`fdm3-last-good-r`) carry the cell's own r at the last 3 ws1 AW(exf) events of each trade. Two buttons on 8793 step to
the previous / next row where 3 or more DIVs print, and 8796 follows 8793's buttons, its row clicks and its trade.

Words in *"..."* are his, from [his_words.md](../octo-freedom/his_words.md). A rule marked MINE is my reading, not his,
until he rules on it.

---

## 0. Status

| page | port | rows | launch (cwd `docs/octo-freedom/1022_v4`) | serving since |
|---|---|---|---|---|
| fdm3-oracle | 8793 | 272,159 rows of 30 s | `python3 -u out/fdm3_oracle.py 8793` | 2026-12-02 18:36:30, from its row cache in 0.8 s (built on test port 8797 in 1,695.5 s while the old 8793 served) |
| fdm3-htf-oracle | 8796 | 136,079 rows of 60 s | `FDM3_VW_SWAP=0 python3 -u out/fdm3_htf_oracle.py 8796` | 2026-12-02 18:36:30, from its row cache in 0.6 s (built on test port 8798 in 470.7 s) |

- Both read their rows from `optimus9/orchestration/.rpl_cache/fdm3_rows/<settings>` (8793 `b84404017bb9f555`, 8796
  `53d5bd33756445af`) when nothing they read has changed. `FDM3_ROWS_CHECK=1` before a launch says whether it will.
- The test pages 8797 / 8798 that built and checked the 1202 ws15Mage reset are stopped. 8793's rows equal 8797's and
  8796's equal 8798's, every byte of both trades, and no meta key differs.
- The page script no longer draws the separate DIV / PM line (his 1126 line, joined to the r line at 1201).

---

## 1. The cell, top to bottom

| line | prints | his words | home |
|---|---|---|---|
| 1 top line | the high (LONG) / low (SHORT) of the r line since the cell Mage last crossed 50, 0 dp \| the raw minutes since it | 1129 *"for each cell, for a long trade, print the high extremum before the row. for a short trade, print the low extremum  (0dp)"*, *"replace velocity with raw minutes"*; 1201 *"now, it will reset when ws{TF}Mage crosses 50"*; 1202 ws15Mage on lines of 15 minutes or more (section 2) | [fdm3_extremum.py](fdm3_extremum.py) |
| 2 r line | the cell's ws{TF}r, 1 dp, grey; on ws1..ws6 of fdm3-oracle a D or P after it, and then the whole line green | 1125: the line values above the TO/AW line, in grey; 1201 *"DIV and PM will be reduced to D and P"* / *"D/P will now print after the line values"* / *"when D and P are printing, the full (value+D/P) line will print in the same green color"* | the page; DIV / PM from [fdm3_div.py](fdm3_div.py) |
| 3 counterside (sky blue) | the cell's r, 0 dp, at the opposing trade's last 3 ws1 AW(exf) captures, oldest first | 1201 second idea; *"navy is too dark. try a sky blue color"*; *"swap the lines: sameside will be the bottom line, counter on the top line"* | [fdm3_last_good_r.py](fdm3_last_good_r.py) |
| 4 sameside | the same at the row's own trade's last 3 captures | 1201 second idea | [fdm3_last_good_r.py](fdm3_last_good_r.py) |
| 5 TO/AW | towards / away with (inf)/(exf) and the b9 band | 1109 onward | towards_away.py, [1119_infence_power.md](1119_infence_power.md) |
| 6 cross | the x / e cross codes | 1110 | the page |

Six 16 px lines, rows 98 px on both pages.

---

## 2. The top line — extremum | minutes (1129, 1201, 1202)

| rule | value | whose |
|---|---|---|
| the pivot | 50 | his 1129 *"using 50 as the pivot"* |
| the side of each row | the cell Mage (the emerging ws{TF}Mage at the row's print bar, the one that paints the cell) against 50 | his 1201 answer, the cell Mage (until 1201 the r line's own side) |
| the side on a line of 15 minutes or more | ws15Mage at the row's print bar against 50: every 8796 column (qws120 30 min, qws240 60 min included) and ws15 on 8793; g15, g30 and ws1..ws14 keep their own cell Mage | his 1202 *"instead of per-TF, now all lines >=15 will reset when ws15Mage crosses 50 (same logic, different trigger)"*, his answer *"Every line"* |
| a cross | starts the new high or low on the cross row itself, on every line of both pages | his 1202 *"remove the 10 row dwell"* |
| a Mage of exactly 50.00 | keeps the side of the row before it | his 1129 *"Keep the last side"* (said of the r line; carried to the Mage at 1201) |
| the values | the printed 1-dp r line | his 1129 *"Printed 1-dp values"* |
| a tie | the later row | his 1129 example: 81.7 at 06:40:30, 06:46:30 and 06:47:00, he took 06:47:00 |
| the tags | kept out of the line cache, one home | his 1129 *"keep the tags out of the line cache"* |
| the label | LONG prints the high, SHORT the low; value 0 dp \| rows back x the row's seconds / 60, unrounded (56.5 on a 30 s row) | his 1129 example (ws10 at 2026-09-03 07:43, 81.7 at 06:47) with his *"replace velocity with raw minutes"* prints 82\|56; font white, size unchanged (*"retain the white font"*) |

---

## 3. The r line and D / P (1125, 1126, 1201)

- The r is ws{TF}r at K len 6, RSI len 6, stoch range 9, read on the 30 s seam (fdm3 knobs `ORACLE_R_CFG`,
  `INFENCE_READ`) - the value the b9 band is placed from.
- D and P come from the DIV / PM byte (his 1126 rule, [fdm3_div.py](fdm3_div.py)) on ws1..ws6 of fdm3-oracle, on the
  row's own trade. His example 2026-09-03 00:38:00 on the SHORT trade prints *"38.1 D, 34.3 P, 16.3 P, 6.3 P, 13.7 P, 18.1 P"*.

---

## 4. `fdm3-last-good-r` — the two three-value lines (1201)

His words: *"to build the two three-value-lines, you'll need the timestamps of the last 3 sameside ws1 AW(exf) events,
and the last 3 counterside ws1 AW(exf) events / -the AW(exf) events will be separated by ws1r crossing 50 / -the correct
"ws1 AW(exf)" event timestamp to capture is the last event before ws1r crosses 50.  there is no wob on the 50 cross /
-the counter-side AW(exf) events will be collected from the opposing trade's events"*.

| step | rule | whose |
|---|---|---|
| the ws1 data | per oracle row (30 s): does the ws1 cell print AW(exf) on each trade; the printed ws1r | his words; on fdm3-htf-oracle his *"htf-oracle will calculate the same ws1 data as oracle, but it will not print a ws1 column"* |
| an event | an entry into AW(exf): a row printing AW(exf) where the row before printed anything else | his answer *"Any entry into AW(exf)"* |
| the stretches | printed ws1r over 50 / under 50; a cross is the first row on the other side | his *"no wob on the 50 cross"* |
| a capture | per stretch and per trade, the last entry | his *"the last event before ws1r crosses 50"* |
| joining | on a SHORT row both lists move when ws1r crosses from over 50 to under 50; on a LONG row from under to over | his *"02:40:30 will become a candidate when ws1r has crossed over then under 50 (for our SHORT example) at 02:57.  if the example was a LONG trade, then the cross would be "under then over 50""* |
| the counter side joins on the same cross | his counterside list at 02:40:30 holds 02:27:30, whose stretch ended on the over -> under cross at 02:30:00 | read from his example |
| the values | each cell's own r on the page row holding the event's oracle row, 0 dp | his *"the values remain 0 dp"*; on 8796 his answer *"The htf row holding it"* |

**His example, ws10 on the SHORT trade at 2026-09-01 02:40:30 (8797, now 8793):**

| list | slot | his time | the page's time | his value | the page's value |
|---|---|---|---|---|---|
| sameside | 3rd to last | 01:15:30 | 01:15:30 | 55 | 55 |
| sameside | 2nd to last | 01:28:00 | 01:28:00 | 41 | 41 |
| sameside | last | 01:56:00 | 01:56:00 | 24 | 24 |
| counterside | 3rd to last | 01:19:30 | 01:22:30 | 57 | 41 |
| counterside | 2nd to last | 01:41:00 | 01:41:00 | 28 | 28 |
| counterside | last | 02:27:30 | 02:27:30 | 23 | 23 |

- **OPEN:** at 01:19:30 the LONG trade's ws1 cell turns TO(inf) -> TO(exf) (white, his 1113 flip). The only entry into
  AW(exf) in that ws1r stretch (over 50 from 01:18:00 to 01:24:30) is 01:22:30, ws10r 40.8. Not ruled.
- 02:40:30 joins the sameside list at 2026-09-01 02:57:00, as his words say: ws10 prints 41\|24\|9 over 28\|23\|22 there.

**Counts on the tape (both pages, the same ws1 data):**

| | SHORT trade | LONG trade |
|---|---|---|
| ws1 entries into AW(exf) | 6,866 | 6,454 |
| captures (one per ws1r stretch with an entry) | 5,167 | 4,986 |
| ws1r stretches | 18,617 | 18,617 |
| rows whose printed ws1r is exactly 50.0 | 497 | 497 |

---

## 5. PREV >=3 DIV / NEXT >=3 DIV (1202, fdm3-oracle)

His words: *"a button that jumps to the next oracle row where >= 3 DIVs have printed"*, *"add a PREV >=3 button as
well thanks.  it can sit above the NEXT >=3 button"*, *"for both 8797 and 8798: when the row is selected by the button,
locate the row at the bottom of the window so that I can see the incoming data"*, *"should the button also highlight
the row it finds, like a click does?  yes please"*.

| rule | value | whose |
|---|---|---|
| the row | 3 or more of ws1..ws6 print D, on the trade on screen | his >= 3; D only (P is PM, not a DIV) is MY reading of *"DIVs"* |
| where it searches from | the row after (NEXT) / before (PREV) the bottom row on screen; the row the last press placed while the view has not moved | MINE |
| where the row goes | the bottom of the window, its lower edge on the window's lower edge | his |
| the highlight | the row becomes the clicked row | his *"yes please"* |
| the buttons | PREV over NEXT, right of MID DAY | his *"it can sit above the NEXT >=3 button"*; sizes and labels MINE |
| the keys | alt-p presses PREV, alt-n presses NEXT; read by key position; a key while a search runs does nothing | his 1202 *"can you assign alt-p and alt-n to the PREV and NEXT buttons?"*; the position, the busy rule and the "(alt-n)" / "(alt-p)" in the button titles MINE |

| rows the button lands on | SHORT trade | LONG trade |
|---|---|---|
| 3 or more D | 3,897 (3,698 runs, the longest 2 rows) | 3,815 (3,614 runs, the longest 3 rows) |
| 3 or more D or P (not used) | 11,260 | 10,809 |

---

## 6. The paired view (1202)

His words: *"when the button is clicked in oracle 8797, can htf-oracle 8798 navigate to the same 1minute row?"*, *"if I
manually click on an 8797 row, can you make 8798 update as well?"*, *"lets keep the long and short in sync as well"*.

| on fdm3-oracle (8793) | fdm3-htf-oracle (8796) |
|---|---|
| PREV / NEXT >=3 DIV | the 1-minute row holding the row's open time goes to the bottom, highlighted |
| a click that highlights a row | the same |
| a click that clears the highlight | nothing (MINE) |
| the trade button | the same trade; and a trade picked on 8796 moves 8793 (MINE: both ways) |
| scrolling, the calendars, UP / DN / MID | nothing |

How: the htf page's own server holds the last row time and the last trade at `GET /goto` (`?t=<ms>` sets the time,
`?flip=0|1` the trade); both pages ask it once a second. The oracle page finds its htf page by port: 8793 -> 8796,
8797 -> 8798. A reload does not jump to an old row; it does take the last trade.

---

## 7. THE KNOBS — identified and sublime

IDENTIFIED: a value with a name in the code. SUBLIME: a rule the code applies without a name - moving it changes rows
just as much. Reading order is the cell's order. `ORACLE_R_CFG` and `INFENCE_READ` (#11) are the only fdm3 knobs here, with
env overrides `W_FDM3_<NAME>`, ruled in [fdm3_knobs.py](fdm3_knobs.py); every other value is fixed in the file named.

| # | knob | value | kind | where | whose | moving it changes |
|---|---|---|---|---|---|---|
| 1 | `RESET_TF` | 15 minutes | identified | fdm3_extremum.py `RESET_TF`, `reset_tf` | his 1202 ">=15", "ws15Mage" | which lines reset on ws15Mage |
| 2 | `P50` (top line pivot) | 50.0 | identified | fdm3_extremum.py | his 1129 | the top line's sides |
| 3 | the top line's side source | the cell Mage at the print bar; ws15Mage's at the print bar on a line of `RESET_TF` minutes or more | sublime | fdm3_oracle.py `MGS`, `EVS` -> `EV.walk` | his 1201, 1202 | every top-line reset |
| 4 | a Mage of exactly 50.00 | keeps the last side | sublime | `EV.mage_side` (0) | his 1129 rule, carried to the Mage | rare resets |
| 5 | a row with no Mage or no r | skipped: neither starts nor ends a stretch | sublime | `EV.walk` | MINE | warm-up rows |
| 6 | a new run's tag | starts from the run's own rows, its cross row included | sublime | `EV.walk` | MINE | the first value of each stretch |
| 7 | a tie | the later row | sublime | `EV.walk` (`>=` / `<=`) | his 1129 example | the minutes on ties |
| 8 | the tags as they stood BEFORE the row | the row itself is not in its own tag | sublime | `EV.walk` | MINE | no tag on its own row |
| 9 | 0 dp | half up from the printed 1 dp (`(x10 + 5) // 10`) | sublime | fdm3_extremum.py, fdm3_last_good_r.py | MINE (the page's toFixed) | values ending .5 |
| 10 | the minutes | rows back x row seconds / 60, unrounded | identified | the page script (`meta.step`) | his "raw minutes" | - |
| 11 | the r line | ws{TF}r 6,6,9, closed-prev 30 s seam, 1 dp | identified | `ORACLE_R_CFG`, `INFENCE_READ` | his 1121 / 1122 / 1125 | every r value on every line |
| 12 | D / P colour | #39ff14, the whole line | identified | page CSS `span.rv.dp` | his "same green"; the hex MINE (1126) | - |
| 13 | D / P lines | ws1..ws6 | identified | `DIV_TFS` | his 1126 | which cells print D / P |
| 14 | `SLOTS` | 3 | identified | fdm3_last_good_r.py | his "last 3" | values per line |
| 15 | the event line | ws1 | sublime | fdm3_oracle.py `TA.load([1])` / `ST[1]` | his "ws1 AW(exf)" | every capture |
| 16 | the event | an entry into AW(exf) (code TA.AW + 2) | identified | `LG.captures` | his answer | 67 SHORT / 66 LONG captures against "TO -> AW(exf) only" |
| 17 | the ex-fence of AW(exf) | 23 / 77 | sublime | `FNC` (his 1115 lock) via `TA.exf_mask` | his 1115 | which AW rows are (exf) |
| 18 | the "-" mask on ws1 | 50, emerging r | sublime | `UNTAG50` | his 1120 | AW(exf) rows on the counter side of 50 |
| 19 | the ws1r of the stretches | the printed ws1r (closed-prev 30 s), not the emerging r | sublime | `ifp_value(_, 1)` | MINE (the line he reads) | cross rows by a row here and there |
| 20 | the 50 of the stretches | 50.0, no hold | identified | `LG.P50` | his "no wob" | every stretch |
| 21 | a printed ws1r of exactly 50.0, or none | keeps the last side | sublime | `LG.r_side` | MINE, from his 1129 "Keep the last side" | 497 rows |
| 22 | the tape's first row | is no entry | sublime | `LG.captures` | MINE | the first row only |
| 23 | the capture | the last entry per stretch, per trade | sublime | `LG.captures` | his | which event a stretch gives |
| 24 | the join | SHORT row: over -> under; LONG row: under -> over | sublime | `LG.joins` | his example | when a capture first prints |
| 25 | the counterside's join | the row's own cross direction | sublime | `LG.joins(…, S)` | read from his example | when a counterside capture first prints |
| 26 | the opposing trade | the flip set (`fl` -> `1 - fl`) | sublime | the `LGS` block | his "opposing trade's events" | - |
| 27 | the value's row | the page row holding the event's oracle row | sublime | `LG.holding_row` | his "The htf row holding it" | 8796's values for events on :00 rows |
| 28 | the htf join row | the first row whose print bar is at or after oracle's cross row's print bar | sublime | `LG.slots` on 8796's `prt` | MINE | when 8796 first prints a capture |
| 29 | the htf ws1 run | towards/away on ws1 alone: fence 23, reset 33, "-" at 50, lift v4, x race winner, A on ws1 | sublime | the `LGA` block | MINE: the same knobs as oracle's run | 8796's ws1 data - checked equal to 8793's |
| 30 | a missing slot | "-" | sublime | `LG.values` (255) | MINE | warm-up rows |
| 31 | the line order | counterside over sameside | identified | page script `d.lc` before `d.lg` | his "swap the lines" | - |
| 32 | the counterside colour | #87ceeb (CSS sky blue) | identified | page CSS `span.lg.lc` | his "sky blue"; the hex MINE | - |
| 33 | the two lines' size | 10px, the TO/AW line's | identified | page CSS `span.lg` | his | - |
| 34 | the row height | 98 px (six 16 px lines) | identified | page CSS `.rl6` | MINE, the 1125 rule | rows on screen |
| 35 | the DIV count | 3 | identified | page script `n >= 3` | his ">= 3" | rows the buttons land on |
| 36 | DIV = D only | the DIV byte 1, not P (2) | sublime | page script `=== 1` | MY reading of "DIVs" | 3,897 rows against 11,260 (SHORT) |
| 37 | the cells counted | ws1..ws6 | sublime | `meta.divtfs` | his 1126 | - |
| 38 | the trade searched | the one on screen | sublime | `FLIP` | MINE | - |
| 39 | the search start | after / before the bottom row on screen, or the last press's row while the view is unmoved | sublime | `seek` | MINE | where a press lands after a scroll |
| 40 | the scroll tolerance | 2 px | identified | `bottomRow`, `seek` | MINE | - |
| 41 | the search reach | the tape's end, no cap | sublime | `seek` | MINE | - |
| 42 | the placed row | at the bottom, highlighted | identified | `mark` / `toBottom` | his | - |
| 43 | the port pairs | 8793 -> 8796, 8797 -> 8798 | identified | page script `PEER` | MINE | which page follows |
| 44 | the ask | once a second | identified | page script `setTimeout(…, 1000)` | MINE | the follow's delay |
| 45 | the htf row of a time | the 1-minute row holding the oracle row's open time | sublime | `Math.floor((t - t0) / step)` | his "same 1minute row" | - |
| 46 | what the htf page follows | the DIV buttons, a click that highlights, the trade | sublime | `toPeer`, `fpoll` | his three asks | - |
| 47 | a click that clears | sends nothing | sublime | the click handler | MINE | - |
| 48 | a reload | does not jump to the last row; takes the last trade | sublime | `poll`, `fpoll` | MINE | - |
| 49 | the trade sync | both ways | sublime | `fpoll` on both pages | MINE | - |
| 50 | the host | the page's own hostname for the other port | sublime | `location.hostname` | MINE | both pages must be opened on the same host |
| 51 | a line's minutes for `RESET_TF` | its TF; qws120 30, qws240 60 (the q columns' own TF), g15 0.25, g30 0.5 | sublime | fdm3_oracle.py `QT`, `ln.tf_seconds` | MINE | whether qws120 / qws240 reset on ws15Mage |
| 52 | the keys | alt-p, alt-n, by key position (`KeyP`, `KeyN`), no ctrl / shift / meta | identified | page script `keydown` | his 1202; the position MINE | - |

---

## 8. Open

- His counterside 01:19:30 against the page's 01:22:30 (section 4).
- Two trade clicks inside one second can reach the htf server out of order; the pair then shows the earlier click.

---

## 9. Checks at the bank

| check | result |
|---|---|
| fdm3-last-good-r against a separate forward-loop build from the oracle's printed ws1 rows | 8797: 0 of 18,506,812 line-rows off; 8798: 0 of 9,797,688 |
| 8798's own ws1 run against 8797's printed ws1 rows | entries, captures and stretches equal (6,866 / 6,454; 5,167 / 4,986; 18,617) |
| every other byte against the pages before 1201 | equal on both trades, both pages |
| the top line against a run-length construction (1201) | 0 of 34,000 off on 8797, 0 of 36,000 on 8798 |
| live 8796 against 8798, live 8793 against 8797 | every byte equal, both trades |
| `/goto` | read, set, a trade outside 0 / 1 ignored, `Access-Control-Allow-Origin: *` |
| the top line against a separate forward loop on the served r line and Mage paint (1202 ws15Mage reset) | 8797: 0 of 4,626,703 cells off; 8798: 0 of 2,449,422 |
| every byte outside the top line against the pages before 1202 | equal on both trades, both pages |
| live 8793 against 8797, live 8796 against 8798 (1202 switch) | 0 of 68,039,750 / 0 of 38,102,120 bytes differ on each trade; no meta key differs |
| the alt-p / alt-n keys in headless Chrome (Windows side) | the page script parses; alt-n -> NEXT, alt-p -> PREV; n alone, ctrl-alt-n, alt-shift-p, alt-x and alt-n during a search -> nothing |
| the buttons, the follow and the trade sync in a browser | not checked by me |

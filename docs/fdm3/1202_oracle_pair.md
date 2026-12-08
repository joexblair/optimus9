# fdm3-ltf-oracle + fdm3-htf-oracle — the cell lines and the paired view (his 1129, 1201, 1202, 1203, 1204)

GOAL: one place that says what every line of a ws{TF} cell prints, what the DIV buttons do, how the two pages move
together, and every knob behind them — the ones with a name in the code and the ones the code applies without a name.

**Plainly:** the machine is the pair of pages 8793 (fdm3-ltf-oracle, 30 s rows - fdm3-oracle until his 1202 rename) and
8796 (fdm3-htf-oracle, 1-minute rows), banked 2026-12-02 at his *"bank it and make this the machine"* and rebuilt
2026-12-04 at his *"build it on the prod ports and make it the machine"*. Each cell prints six lines: `fdm3-r-extremum`
on top, `fdm3-divpm-r-diff` under it (his 1204 names), the two `fdm3-last-good-r` lines, TO/AW and the cross. A DIV/PM
column on 8793 prints the D's and P's of ws1..ws6. Two buttons on 8793 step to the previous / next `divpm-checkpoint`:
a row with 3 or more DIVs, or (since 2026-12-05 20:58) a DIV/PM row where at least `fdm3-cp-892-override-count` (5) of
ws4..ws15 + ws20..ws30 print an r over 100 - `fdm3-cp-892-override-fence` (92, long trade) / under it (8, short trade) -
the 1204 gate 2 (more than 5 of ws1..ws15) is gone. 8796 follows 8793's buttons, its row clicks and its trade.

Words in *"..."* are his, from [his_words.md](../octo-freedom/his_words.md). A rule marked MINE is my reading, not his,
until he rules on it.

---

## 0. Status

| page | port | rows | launch (cwd `docs/octo-freedom/1022_v4`) | serving since |
|---|---|---|---|---|
| fdm3-ltf-oracle | 8793 | 272,159 rows of 30 s | `python3 -u out/fdm3_oracle.py 8793` | 2026-12-06 00:57:09 (the RSI top line, his 1206 *"switch 8793 /8796 to the RSI top line build"*), from its row cache in 0.9 s (built on spare port 8801 in 2,279.1 s); before it, 2026-12-05 20:58:47 (the ex-8/92 checkpoint) |
| fdm3-htf-oracle | 8796 | 136,079 rows of 60 s | `FDM3_VW_SWAP=0 python3 -u out/fdm3_htf_oracle.py 8796` | 2026-12-06 00:57:09 (the RSI top line), from its row cache in 0.8 s (built on spare port 8802 in 866.2 s); before it, 2026-12-04 17:25:20 |

- His 1204 *"build it on the prod ports and make it the machine"*: both pages dark from 2026-12-04 17:25:14 to 17:25:20.
- His 1205 *"switch 8793"*: 8793 dark from 2026-12-05 20:58:40 to about 20:58:47; 8796 not restarted (8800, built on the
  same knobs, served 0 differing bytes against it, both trades). 8793's rows equal 8799's, every byte of both trades
  (stride 263: the two ex-8/92 count bytes, long then short), and no meta key differs.
- His 1206 *"switch 8793 /8796 to the RSI top line build"*: both pages dark from 2026-12-06 00:56:55 to 00:57:09. Every
  served byte equals the test pair (8793 = 8801, 8796 = 8802), both trades, no meta key differs; stride 280 / 316. On the
  test pair before the switch: every byte outside the top line equal to the 1205 pages, both trades; the top line equal to
  a second construction (raw RSI at the print bar - 1, the served cell paint) on all 4,626,703 / 2,449,422 cells per trade.
  8801 / 8802 and 8799 / 8800 (the 1204 top line) still serve.
- Both read their rows from `optimus9/orchestration/.rpl_cache/fdm3_rows/<settings>` (8793 `b84404017bb9f555`, 8796
  `53d5bd33756445af`, both since 2026-12-06) when nothing they read has changed. `FDM3_ROWS_CHECK=1` before a launch says whether it will.
- 1204: 8793's rows equalled 8799's and 8801's, 8796's 8800's and 8802's. Spare ports 8801 / 8802 stopped; test pairs
  8797 / 8798 and 8799 / 8800 stopped 2026-12-05 00:01, his *"8793 and 8796 are now my prod.  the others can be shut down"*.
- 1205: 8799 / 8800 started again 2026-12-05 17:27:29 for the ex-8/92 build; still serving after the switch.
- The page script no longer draws the pre-1202 r line (D / P after the value): every serving page sends the r diff.

---

## 1. The cell, top to bottom

| line | prints | his words | home |
|---|---|---|---|
| 1 `fdm3-r-extremum` (top line) | the RSI under the cell's r line, 2 dp \| the rows since the count last reset (section 2) | 1205 *"the row's new text will print the rsi augmentation, and the "bars since last extreme was printed""*, *"use C"* | [fdm3_extremum.py](fdm3_extremum.py), [fdm3_rsi_cache.py](fdm3_rsi_cache.py) |
| 2 `fdm3-divpm-r-diff` (the r line) | the r diff since the last kept DIV/PM row, 0 dp with its sign, then \| and the cell's ws{TF}r, 1 dp, grey - "+0 \|64.1"; the diff on ws2..ws15 of fdm3-ltf-oracle (g15, g30 and ws1 print the r alone) and on every line of fdm3-htf-oracle; on a DIV/PM row the line is green on every column (section 3) | 1125: the line values above the TO/AW line, in grey; 1202 *"for each r-line from ws2-ws15 in ltf-oracle, and for all htf lines, a new mech will be created to show the r-value diff since the last DIV/PM row"* / *"the existing green font will be applied to the r-values line, for every column in the row. ie, for g15 to ws15, the r-line value's will be painted green"*; 1203 the 1-minute gap | fdm3_oracle.py `rd_at`, `r_diff`; DIV / PM from [fdm3_div.py](fdm3_div.py) |
| 3 counterside (sky blue) | the cell's r, 0 dp, at the opposing trade's last 3 ws1 AW(exf) captures, oldest first | 1201 second idea; *"navy is too dark. try a sky blue color"*; *"swap the lines: sameside will be the bottom line, counter on the top line"* | [fdm3_last_good_r.py](fdm3_last_good_r.py) |
| 4 sameside | the same at the row's own trade's last 3 captures | 1201 second idea | [fdm3_last_good_r.py](fdm3_last_good_r.py) |
| 5 TO/AW | towards / away with (inf)/(exf) and the b9 band | 1109 onward | towards_away.py, [1119_infence_power.md](1119_infence_power.md) |
| 6 cross | the x / e cross codes | 1110 | the page |

Six 16 px lines, rows 98 px on both pages. The D's and P's print in fdm3-ltf-oracle's DIV/PM column, right of ws15
(section 3); until 1202 they printed after the r value.

His 1204 names, *"your naming picks are good 🙏🏻 formalise them both"*: line 1 is `fdm3-r-extremum`, line 2 is
`fdm3-divpm-r-diff`, on both pages.

---

## 2. `fdm3-r-extremum` — the top line, RSI | count (1205, 1206)

His 1205 *"we can augment the top line data using the stoch rsi line's rsi values, which will give us the precision we
need to target the market's peaks and troughs"* / *"we'll update the top row for both ltf and htf oracle"*, his ws20
example *"1845 90.38|1 1846 89.68|2 1847 89.27|3 1848 89.38|1"*. Live on 8793 / 8796 since 2026-12-06 00:57:09.

| rule | value | whose |
|---|---|---|
| the value | the RSI under the cell's r line - `rsi_d` of his 1108 pin reader, at the r config the line's own r is built on (6,6,9; qws120 / qws240 24,24,36) - 2 dp, trailing zeros dropped ("89.6") | his 1205 *"using 2dp"*; his example *"88.5"* for the zeros |
| the read | the bar the row's r line reads: the last 5 s bar of the last closed 30 s slot (x:25 / x:55), so the value cannot change after it prints | his 1205 *"which ever prints earliest, so long as it's a secured value"* |
| the count | 1 on a row whose RSI is higher (LONG) / lower (SHORT) than the row before's at 2 dp; equal is not higher; any other row on the trade's side is the row before's count + 1 | his 1205 *"the count will reset to 1 only when a higher (for long, lower for short) rsi value prints"*, *"higher than what? the row before"* |
| the reset | the row the side crosses onto the trade's side prints 1; on the other side the count keeps growing until the next cross | his 1205 *"I think we still need the reset process"*, *"use C"* |
| the side of each row | the cell Mage (the emerging ws{TF}Mage at the row's print bar) against 50; a line of 15 minutes or more reads ws15Mage (every 8796 column, ws15 on 8793) | his 1201, 1202 |
| a Mage of exactly 50.00 | keeps the side of the row before it | his 1129 *"Keep the last side"* |
| the count's unit | the page's rows: 30 s on 8793, 1 minute on 8796 | MINE, stated 1205 before his *"use C"* |
| '-' | no count yet (before the line's first row on the trade's side), or no RSI value | MINE |
| the bytes | 4 per line: RSI x 100 and the count, each a uint16, 65535 none | MINE |

The RSI store: [fdm3_rsi_cache.py](fdm3_rsi_cache.py), 35 columns built in one Jig in 25.8 s, each column's r line from
the same Jig equal to the one the page reads (max diff 0). Rule #6 of his voting sheet's rules 1-6 walk (README, the
walk knobs) reads this line on ws20..ws29: a line counts when it prints {value}|1.

---

## 3. `fdm3-divpm-r-diff` — the r line, the DIV/PM column and the 1-minute gap (1125, 1126, 1202, 1203)

- The r is ws{TF}r at K len 6, RSI len 6, stoch range 9, read on the 30 s seam (fdm3 knobs `ORACLE_R_CFG`,
  `INFENCE_READ`) - the value the b9 band is placed from.
- D and P come from the DIV / PM byte (his 1126 rule, [fdm3_div.py](fdm3_div.py)) on ws1..ws6, on the row's own trade.
  His example 2026-09-03 00:38:00 on the SHORT trade prints *"38.1 D, 34.3 P, 16.3 P, 6.3 P, 13.7 P, 18.1 P"*.

**The DIV/PM column (1202, fdm3-ltf-oracle):**

| rule | value | whose |
|---|---|---|
| where | in the ws16-22 sum column's place, its width; the sum column is gone | his 1202 *"replace the ws16/22 column with a new DIV/PM column"* |
| the lines | two: the D's on top, the P's under, one place per ws1..ws6, ws1 first; a place prints a space when the other line carries its letter | his 1202 *"the data will be presented in a 2 line format - the D's will be on the top row, and the P's will be on the bottom line. both lines will print a space if the other line is carrying a value"*, his answer *"D on top"*; ws1 first and the monospace font MINE |
| the green | a DIV/PM row paints the r line green on every column, g15 to ws15 | his 1202 *"the existing green font will be applied to the r-values line, for every column in the row. ie, for g15 to ws15, the r-line value's will be painted green"* |

**`fdm3-divpm-r-diff` (1202, 1203; named 1204):**

| rule | value | whose |
|---|---|---|
| the lines | fdm3-ltf-oracle ws2..ws15; fdm3-htf-oracle every line (18) | his 1202 *"for each r-line from ws2-ws15 in ltf-oracle, and for all htf lines, a new mech will be created to show the r-value diff since the last DIV/PM row"* |
| a DIV/PM row | any of ws1..ws6 prints D or P, on the row's own trade; no minimum count | his *"there is no requirement for a minimum DIV count"*, his answer *"Any D or P"* |
| the DIV/PM row on fdm3-htf-oracle | the 1-minute row holding the 30 s DIV/PM row | his 1201 *"The htf row holding it"* |
| the diff | the printed r on this row less the printed r on the last kept DIV/PM row before it; 0 dp, half away from zero | his 1202 example, his answer *"Round"* |
| the seam | a DIV/PM row prints against the kept DIV/PM row before it; its own r is the tag from the next row on | his 1202 *"the div/pm rows are all printing diff +0.  move the seam one row forward, so that I can see the diff between this div/pm row vs the last div/pm row"*, *"08-30 0701 data should show me the diff between 0657 and 0701"* |
| the tag | carried forward from the DIV/PM row, not searched for backwards | his *"at every div/pm trigger row, collect the r value and tag it (tag rather than look back so that we are optimised for real-time )"* |
| the gap, `fdm3-min-divpm-update-gap` | 1 minute: a DIV/PM row 1 minute or less after the DIV/PM row before it takes no tag, and prints against the base the kept row before it printed against | his 1203 *"if two div/pm rows trigger 1 minute apart, retain the first dataset and drop the second dataset"*, his answer *"Same base as 21:03 (Recommended)"*, his knob *"make the div/pm separation value a {knob:1,'fdm3-min-divpm-update-gap'} minute(s)"*; banked 1204 |
| 30 s apart; the row the gap is read from | 30 s counts as 1 minute or less; the gap is read from the DIV/PM row before, kept or dropped, so a run keeps only its first | MINE |
| "-" | no DIV/PM row before this one on the trade, or no r on the tag row or on this row | MINE |
| a diff that rounds to 0 | "+0" (a -0.4 prints "+0") | his format "+0 \|64.1"; the -0.4 case OPEN (section 8) |

**His examples, on the served rows of 8799 / 8800 (`fdm3-divpm-r-diff` \| r):**

| page | trade | row | DIV/PM ws1..ws6 | ws3 | ws4 | ws8 | ws12 |
|---|---|---|---|---|---|---|---|
| fdm3-ltf-oracle | LONG | 2026-08-30 06:57:00 | DDDPDD | +10 \|64.1 | +12 \|88.9 | +12 \|90.4 | +0 \|89.7 |
| fdm3-ltf-oracle | LONG | 2026-08-30 07:01:00 | DDDPDD | -2 \|61.7 | -9 \|79.8 | +0 \|90.0 | -5 \|84.5 |

| page | trade | row | ws20 | ws30 | ws60 | ws240 |
|---|---|---|---|---|---|---|
| fdm3-htf-oracle | SHORT | 2026-08-30 21:03:00 | +2 \|37.2 | +2 \|11.9 | -5 \|12.0 | -2 \|10.5 |
| fdm3-htf-oracle | SHORT | 2026-08-30 21:04:00 | +2 \|37.1 | +2 \|11.8 | -5 \|12.0 | -2 \|10.5 |
| fdm3-htf-oracle | SHORT | 2026-08-30 21:05:00 | -1 \|36.5 | -1 \|11.3 | +0 \|11.8 | +0 \|10.5 |

- 07:01:00 prints against 06:57:00, the DIV/PM row before it; 06:57:00 prints against 06:51:00.
- 21:04:00 is 1 minute after the 21:03:00 DIV/PM row: dropped, so it prints against 20:57:00 as 21:03:00 does (before
  1203 it printed +0 on all four). 21:05:00 prints against 21:03:00's r.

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

## 5. PREV / NEXT checkpoint (1202, 1204, fdm3-ltf-oracle)

### 5a. The >=3 DIV gate (1202)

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

### 5b. Gate 2, and the buttons as PREV / NEXT checkpoint (1204; the machine 2026-12-04 to 2026-12-05 20:58 - REPLACED by 5c)

His words: *"modify the PREV and NEXT buttons.  they currently move to the next (per trade) div/pm pattern having >=3
DIV, which fdm3 is using to create a checkpoint."*, *"the '>=3 DIV' gate will now have a sibling gate that needs to be
accessible from oracle's buttons:  when a div/pm row appears, count the number of fields that are >92 for a long trade,
or <8 for a short trade."*, *"if the count is > {knob:5,'fdm3-divpm-gate2-count'}, then the row will be a
`divpm-checkpoint`"*, *"refer 261204_oracle_button_move.png for a UI update"*.

His answers: *"The r line's value after the | (82.6 in "-1 |82.6") on ws1..ws15.  (no g lines)"*, *"Yes, every DIV/PM
row (Recommended)"*, *"One pair, either gate"*.

| rule | value | whose |
|---|---|---|
| a stop | a row that passes the >=3 DIV gate (above) OR gate 2 | his *"One pair, either gate"* |
| gate 2's row | a DIV/PM row: any of ws1..ws6 prints D or P on the trade on screen; a row the 1-minute gap (`fdm3-min-divpm-update-gap`) drops counts too | his 1202 *"Any D or P"*, his 1204 *"Yes, every DIV/PM row"* |
| gate 2's fields | the r value (after the \|) on ws1..ws15, no g lines | his answer |
| gate 2's test | more than `fdm3-divpm-gate2-count` (5) fields over 92 on the long trade, under 8 on the short | his `>92`, `<8`, `> {knob:5}` |
| strict, on the printed value | 92.0 is not over 92; the r x 10 the row stores (920 / 80) | MINE (his > and <, on what he reads) |
| a line with no r | does not count | MINE |
| the buttons | PREV checkpoint over NEXT checkpoint, in the jump block | the labels from the drawing he picked; 104 px MINE |
| the keys, the search, where the row goes, the htf page follows | as the >=3 DIV buttons (above, and section 6) | his 1202 rules, carried |
| the layout (his drawing) | the long / short button and the jump block (UP 2hr / DN 2hr, MID DAY, PREV / NEXT) right of the calendars; the A buttons and the info table at the strip's right end, the table under the A buttons, as wide as before | his drawing; the alignments, gaps and the table's width MINE |
| which pages | a page whose server sends `meta.cp` (8793 and 8799); a page started before 1204 (8797) keeps the >=3 DIV buttons and its old layout on reload | MINE: the page script is shared and re-read on every load |
| since 2026-12-05 20:58 | section 5c replaces this gate on 8793 | his 1205 *"switch 8793"* |

| rows the buttons land on (cp_check.py on the served rows; the page's own search code run on the same bytes: 0 rows differ) | SHORT trade | LONG trade |
|---|---|---|
| DIV/PM rows | 11,263 | 10,812 |
| >=3 DIV | 3,897 | 3,815 |
| gate 2 | 537 | 424 |
| both gates | 421 | 293 |
| stops, either gate | 4,013 | 3,946 |

### 5c. The ex-8/92 checkpoint (1205; built on 8799 / 8800, LIVE on 8793 since 2026-12-05 20:58:47)

His words: *"the " at least 5 lines of ws4-15 + ws20-30 printing..." rule:  it replaces the existing "more then 5 of
ws1-15...""*, *"let's make the rule ex 8/92 (to honour the existing rule's intent). {knob:5, 'fdm3-cp-892-override-count'}
and (100 - {knob:8,'fdm3-cp-892-override-fence'}).  note the standard fence knob format"*, *"yes, build the ex-8/92
checkpoint on a spare port"*, *"switch 8793"*.

| rule | value | whose |
|---|---|---|
| a stop | a row with 3 or more D on ws1..ws6, OR a DIV/PM row passing the count below | his rule #3 on the voting sheet |
| the lines | ws4..ws15 r as 8793 prints it, + ws20..ws30 r as 8796 prints it | his |
| the count | at least `fdm3-cp-892-override-count` (5) lines over 100 - `fdm3-cp-892-override-fence` (92) on the long trade, under it (8) on the short; strict, on the printed r x 10 | his; strict MINE, as gate 2 |
| the htf row read | the last 1-minute row printed at or before the ltf row (the minute seam) - causal; asserted | MINE |
| where it lives | two bytes per row (long, short), the same in every state; `meta.cp` = {n, o, fence, ltf, htf} | MINE |

| checks before the switch (2026-12-05) | result |
|---|---|
| 8800 against 8796, every byte, both trades | 0 differ |
| 8799 against 8793, every byte but the 2 count bytes, both trades | 0 differ |
| the count bytes against a recount from 8799's ws4..15 + 8800's printed ws20..30 | 0 differ, both sides, both trades |
| LONG checkpoints 2026-08-29..08-31 against his voting sheet's | 119 = 119, the same rows |
| 8793 after the switch against 8799 | 0 bytes differ, both trades; no meta key differs |

| checkpoints on the whole tape | 1204 gate 2 | ex-8/92 | in both | gate 2 only | ex-8/92 only |
|---|---|---|---|---|---|
| LONG | 3,946 | 4,119 | 3,936 | 10 | 183 |
| SHORT | 4,013 | 4,314 | 4,006 | 7 | 308 |

---

## 6. The paired view (1202)

His words: *"when the button is clicked in oracle 8797, can htf-oracle 8798 navigate to the same 1minute row?"*, *"if I
manually click on an 8797 row, can you make 8798 update as well?"*, *"lets keep the long and short in sync as well"*.

| on fdm3-ltf-oracle (8793) | fdm3-htf-oracle (8796) |
|---|---|
| PREV / NEXT checkpoint | the 1-minute row holding the row's open time goes to the bottom, highlighted |
| a click that highlights a row | the same |
| up / down arrow (alt or not): the highlight moves 1 minute (2 rows), to the bottom | the same minute's row, at the bottom, highlighted |
| a click that clears the highlight | nothing (MINE) |
| the trade button | the same trade; and a trade picked on 8796 moves 8793 (MINE: both ways) |
| scrolling, the calendars, UP / DN / MID | nothing |

How: the htf page's own server holds the last row time and the last trade at `GET /goto` (`?t=<ms>` sets the time,
`?flip=0|1` the trade); both pages ask it once a second. The oracle page finds its htf page by port: 8793 -> 8796,
8797 -> 8798, 8799 -> 8800. A reload does not jump to an old row; it does take the last trade.

---

## 7. THE KNOBS — identified and sublime

IDENTIFIED: a value with a name in the code. SUBLIME: a rule the code applies without a name - moving it changes rows
just as much. Reading order is the cell's order. `ORACLE_R_CFG` and `INFENCE_READ` (#11), `fdm3-divpm-gate2-count` (#55) and
`fdm3-min-divpm-update-gap` (#60) are the fdm3 knobs here, with env overrides `W_FDM3_<NAME>`, ruled in
[fdm3_knobs.py](fdm3_knobs.py) (the last two banked 2026-12-04, his *"commit push and update specs/knobs"*); every other
value is fixed in the file named.

| # | knob | value | kind | where | whose | moving it changes |
|---|---|---|---|---|---|---|
| 1 | `RESET_TF` | 15 minutes | identified | fdm3_extremum.py `RESET_TF`, `reset_tf` | his 1202 ">=15", "ws15Mage" | which lines reset on ws15Mage |
| 2 | the top line's pivot | 50.00 on the Mage | sublime | `EV.mage_side` | his 1129, carried to the Mage at 1201 | the top line's sides |
| 3 | the top line's side source | the cell Mage at the print bar; ws15Mage's at the print bar on a line of `RESET_TF` minutes or more | sublime | fdm3_oracle.py `MGS`, `EVS` -> `EV.walk` | his 1201, 1202 | every top-line reset |
| 4 | a Mage of exactly 50.00 | keeps the last side | sublime | `EV.mage_side` (0) | his 1129 rule, carried to the Mage | rare resets |
| 5 | the RSI read | the x:25 / x:55 bar (the r line's closed 30 s seam) | sublime | fdm3_oracle.py (`CP.series` at `IFP_SEAM_S`) | his 1205 "secured value" | every RSI on the top line |
| 6 | the RSI's 2 dp | half up, as an int x 100 | sublime | `EV.rsi100` | his 1205 "2dp"; half up MINE | the count on near-equal rows |
| 7 | equal at 2 dp | not higher / lower: the count goes on | sublime | `EV.walk` (`>` / `<`) | his 1205 "higher" | the count on equal rows |
| 8 | the other side of 50 | the count keeps growing | sublime | `EV.walk` | his 1205 "use C" | the count off the trade's side |
| 9 | 0 dp (fdm3-last-good-r) | half up from the printed 1 dp (`(x10 + 5) // 10`) | sublime | fdm3_last_good_r.py | MINE (the page's toFixed) | values ending .5 |
| 10 | the count's unit | rows of the page | identified | the page script | MINE, stated 1205 | - |
| 11 | the r line | ws{TF}r 6,6,9, closed-prev 30 s seam, 1 dp | identified | `ORACLE_R_CFG`, `INFENCE_READ` | his 1121 / 1122 / 1125 | every r value on every line |
| 12 | the DIV/PM row colour | #39ff14, the r line of every column on a DIV/PM row | identified | page CSS `span.rv.dp`, page script `dpRow` | his 1202 "for g15 to ws15"; the hex MINE (1126) | - |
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
| 43 | the port pairs | 8793 -> 8796, 8797 -> 8798, 8799 -> 8800 | identified | page script `PEER` | MINE | which page follows |
| 44 | the ask | once a second | identified | page script `setTimeout(…, 1000)` | MINE | the follow's delay |
| 45 | the htf row of a time | the 1-minute row holding the oracle row's open time | sublime | `Math.floor((t - t0) / step)` | his "same 1minute row" | - |
| 46 | what the htf page follows | the DIV buttons, a click that highlights, the trade | sublime | `toPeer`, `fpoll` | his three asks | - |
| 47 | a click that clears | sends nothing | sublime | the click handler | MINE | - |
| 48 | a reload | does not jump to the last row; takes the last trade | sublime | `poll`, `fpoll` | MINE | - |
| 49 | the trade sync | both ways | sublime | `fpoll` on both pages | MINE | - |
| 50 | the host | the page's own hostname for the other port | sublime | `location.hostname` | MINE | both pages must be opened on the same host |
| 51 | a line's minutes for `RESET_TF` | its TF; qws120 30, qws240 60 (the q columns' own TF), g15 0.25, g30 0.5 | sublime | fdm3_oracle.py `QT`, `ln.tf_seconds` | MINE | whether qws120 / qws240 reset on ws15Mage |
| 52 | the keys | alt-p, alt-n, by key position (`KeyP`, `KeyN`), no ctrl / shift / meta | identified | page script `keydown` | his 1202; the position MINE | - |
| 53 | the arrow step | up / down, with or without alt (no ctrl / shift / meta): 1 minute = 60 s / the row's seconds (2 rows on 8793, 1 on 8796); the browser's scroll on those keys stopped | identified | page script `MIN_ROWS`, `keydown` | his 1202 *"can you capture the up and down arrows (alt or raw) to move the highlighted row in jumps of 1 minute?"* | - |
| 54 | where the stepped row goes | the bottom of the window, highlighted; with none highlighted, the step starts from the bottom row on screen; stops at the tape's first / last row; 8796 follows an 8793 step as a click | sublime | `mark`, `bottomRow`, `toPeer` | MINE | - |
| 55 | `fdm3-divpm-gate2-count` | 5 fields; a row needs more than this many | identified, BANKED 1204 (RULED) | fdm3_knobs.py `DIVPM_GATE2_COUNT` -> fdm3_oracle.py `CP_COUNT` -> `meta.cp.n` | his 1204 `{knob:5,'fdm3-divpm-gate2-count'}` | rows the buttons land on |
| 56 | gate 2's levels | over 92 long, under 8 short, strict, on r x 10 (920 / 80) | identified | fdm3_oracle.py `CP_HI`, `CP_LO` | his 1204; strict on the printed value MINE | rows the buttons land on |
| 57 | gate 2's fields | the r on ws1..ws15 | identified | fdm3_oracle.py `CP_LINES` | his answer *"on ws1..ws15.  (no g lines)"* | rows the buttons land on |
| 58 | gate 2's row | any D or P on ws1..ws6, dropped rows included | sublime | page script `seek` (`dp`) | his 1202 / 1204 answers | rows the buttons land on |
| 59 | the two gates | either | sublime | page script `seek` (`n >= 3 \|\| …`) | his *"One pair, either gate"* | rows the buttons land on |
| 60 | `fdm3-min-divpm-update-gap` | 1 minute; a DIV/PM row this close or closer to the one before is dropped | identified, BANKED 1204 (RULED) | fdm3_knobs.py `MIN_DIVPM_UPDATE_GAP` -> fdm3_oracle.py `RD_GAP_MIN` -> `rd_at` | his 1203 `{knob:1,'fdm3-min-divpm-update-gap'}` | every `fdm3-divpm-r-diff` after a dropped row |
| 61 | `fdm3-divpm-r-diff`'s lines | fdm3-ltf-oracle ws2..ws15; fdm3-htf-oracle all 18 | identified | fdm3_oracle.py `RD_LINES` | his 1202 | which cells print a diff |
| 62 | the DIV/PM row of the diff | any D or P on ws1..ws6, the row's own trade | sublime | fdm3_oracle.py `DPR` | his answer "Any D or P" | every tag |
| 63 | the htf DIV/PM row | the 1-minute row holding the 30 s DIV/PM row | sublime | fdm3_oracle.py `DPR` on htf | his 1201 "The htf row holding it" | 8796's tags |
| 64 | the seam | a row reads the last kept DIV/PM row BEFORE it | sublime | `rd_at` (the tag moves after the row) | his 1202 "move the seam one row forward" | every diff on a DIV/PM row |
| 65 | the diff's rounding | 0 dp, half away from zero | identified | `r_diff` | his answer "Round" | values ending .5 |
| 66 | no tag, or no r | "-" | identified | `RD_NONE` (-128) | MINE | warm-up rows |
| 67 | the gap's test | `<=`, so 30 s and 60 s apart are both dropped | sublime | `rd_at` | MINE | 482 of 766 dropped rows (8797 SHORT, 30 s apart) |
| 68 | the row the gap is read from | the DIV/PM row before, kept or dropped | sublime | `rd_at` (`last`) | MINE | runs of 3 or more DIV/PM rows |
| 69 | a diff that rounds to 0 | "+0" | sublime | page script `v >= 0 ? '+'` | his format "+0 \|64.1" | -0.4 .. -0.1 print "+0" |
| 70 | the DIV/PM column | D's over P's, ws1..ws6, ws1 first, monospace, in the ws16-22 sum's place and width | identified | page script `dpc`, `DPM` | his 1202; ws1 first and the font MINE | - |

---

## 8. Open

- His counterside 01:19:30 against the page's 01:22:30 (section 4).
- Two trade clicks inside one second can reach the htf server out of order; the pair then shows the earlier click.
- `fdm3-divpm-r-diff`: a diff from -0.4 to -0.1 rounds to 0 and prints "+0"; "-0" was asked, not ruled.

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
| 1206 RSI top line: every byte outside it against the 1205 pages; it against a second construction | 0 bytes off; 0 of 4,626,703 (8801) / 2,449,422 (8802) cells off per trade |
| 1206 switch: live 8793 against 8801, live 8796 against 8802 | 0 bytes differ on each trade; no meta key differs |
| live 8793 against 8797, live 8796 against 8798 (1202 switch) | 0 of 68,039,750 / 0 of 38,102,120 bytes differ on each trade; no meta key differs |
| the alt-p / alt-n keys in headless Chrome (Windows side) | the page script parses; alt-n -> NEXT, alt-p -> PREV; n alone, ctrl-alt-n, alt-shift-p, alt-x and alt-n during a search -> nothing |
| the buttons, the follow and the trade sync in a browser | not checked by me |
| `fdm3-divpm-r-diff` against a plain forward loop on the served rows (1202 seam, 1203 gap; check_ltf.py) | 0 cells off: 8797 3,810,226 per trade, 8798 2,449,422 per trade |
| the 1-minute gap's rows (`rd_at`) against a plain loop (test_rdat.py, 1203) | 0 rows differ, 8797 / 8798, both trades; dropped 766 / 736 (ltf), 840 / 806 (htf) |
| every byte outside the r diff and the DIV/PM column against the pages before 1202 (check_ltf.py) | 0 bytes differ, every shared block, both pairs |
| PREV / NEXT checkpoint: the page's own search code (run in a JS engine) against a plain count of his rule (cp_check.py, 1204) | 0 rows differ on 8799 and on live 8793, both trades |
| 8799 against 8797, 8800 against 8798 (1204) | 0 of 71,033,499 / 0 of 40,551,542 bytes differ per trade; only meta `cp` differs (8799) |
| the banked knobs (1204) | 61 ruled; `W_FDM3_DIVPM_GATE2_COUNT=4` refuses at import |
| 8801 against 8799, 8802 against 8800 (rows built after the bank) | 0 bytes differ, both trades; no meta key differs |
| live 8793 against 8801 and 8799, live 8796 against 8802 and 8800 (1204 switch) | 0 of 71,033,499 / 0 of 40,551,542 bytes differ on each trade; no meta key differs |
| the checkpoint buttons, his drawing's layout, the follow | his *"8800 and 8799 look good."*; not checked by me in a browser (Windows Chrome cannot be launched from WSL now) |

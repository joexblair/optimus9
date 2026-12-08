# The rules 1-6 voting walk - code bank (2026-12-08)

Banked on his 2026-12-08 *"looks good - thank you.  bank everything, update docs if you need to and commit push all files"*.
The working copies live in the session scratch folder (`.../scratchpad/vote`, where every script `os.chdir`s or is run
from, beside its pickles); these files are the copies that built the sheet he signed off. Knobs: [../fdm3_walk_knobs.py](../fdm3_walk_knobs.py)
(the walk rules, `RULED` = banked) and [../fdm3_knobs.py](../fdm3_knobs.py) (the voters' lookbacks and slacks); every knob
row is in [../README.md](../README.md).

| file | what it is |
|---|---|
| `walk.py` | the page readers (8793 fdm3-ltf-oracle, 8796 fdm3-htf-oracle over HTTP), `voters(T)` (every voter column at a row time, trade-relative), `stall_counts`, `rsi_aligned` |
| `walk_window.py` | THE driver: `select()` - rules #1/#3 (>=3 DIV or ex-8/92 count >= 5), #4 (120 s), the ws5/ws10/geq30 combo and 'dp-honor-htf-1r-rev'; `lb_walk()` - rule #2 (90 s before, 120 s after when the vote is under 0); `rule5()`; `run()` |
| `walk_sheet.py` | the xlsx builder: `harvest2()` his entries into the DB, `build2()` every walk row rebuilt with his cells and formatting by (trade, checkpoint), `append_voter_col` / `move_cols` / `front_col` |
| `walkdb.py` | DB tables `fdm3_walk_profitable`, `fdm3_walk_hand_cols`, `fdm3_walk_row`; `knob_hash(W)` = page knobs + walk knobs + voter weights |
| `full_run_dp.py` | one trade's walk over 2026-08-29 .. 2026-09-03 -> `ww_0829_0903_<side>_dp_<tag>.pkl`; with `DP_HONOR=0` it must reproduce the banked mixed-geq30 walk row for row (the control) |
| `dp_strict_sweep.py` | his 1208 *"the most strict/most restrictive mech that produces my example"*: the 16 'dp-honor-htf-1r-rev' readings through `select()` |
| `build_1208_dp.py`, `build_1208_mind2.py` | the sheet builds he took: the 'dp-honor-htf-1r-rev' column at A; then his *"gate on a minimum of 2 `D`'s"* |
| `261204_fdm3_voting_wip_1208.xlsx` | his wip as written 2026-12-08 00:54:27 - the sheet he signed off |

## State at the bank

| item | value |
|---|---|
| window | 2026-08-29 00:00:00 .. 2026-09-03 23:59:30, both trades (SHORT mirrored) |
| 'dp-honor-htf-1r-rev' | `DP_HONOR` 1, `DP_HONOR_MIN_D` 2, `DP_HONOR_EVERY` 0, `DP_HONOR_LINES` 1, `DP_HONOR_USES` 1, `DP_HONOR_REF` 0; its sheet row is the DIV/PM row itself, offset 0, the vote summed there |
| checkpoints / walk rows | LONG 209 / 208, SHORT 256 / 255 (sheet: LONG 205, SHORT 251 rows after same-time pairs; 456 with his 2026-08-29 14:20:00 hand row) |
| 'dp-honor-htf-1r-rev' rows (column A "yes") | LONG 4, SHORT 6 - 2026-09-01 09:32:00 SHORT (his example) summed vote 7 |
| DB `fdm3_walk_row`, knob hash a183b85bfa90 | '0829-0903 long: dp-honor-htf-1r-rev strictest, min 2 D' (208), '0829-0903 short: mirrored, dp-honor-htf-1r-rev strict, min 2 D' (255) |
| his entries | 139 filled cells carried; 3 'profit able' entries with no row since earlier walks (2026-08-29 10:23:30, 16:08:30, 2026-08-30 00:20:30 LONG), kept in the DB |

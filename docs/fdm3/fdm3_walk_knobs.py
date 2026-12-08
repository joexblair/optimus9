"""fdm3's walk-rule knobs - the rules on Joe's voting sheet's rules tab (transfer/261204_fdm3_voting_draft.xlsx).
BANKED MEANS THE DEFAULT MOVES AND AN OFF-RULED RUN REFUSES - Joe's standing rule.

Their own file, not fdm3_knobs.py: the oracle pages read fdm3_knobs.py, and every edit to it voids both pages' row
caches (a restart of 8793 is then a ~2,000 s full start-up, not ~1 s). The walk rules are read only by the walk, and
they move while Joe writes them, so they live here. The voters' lookbacks stay in fdm3_knobs.py, where they were banked.

Labels: his where he wrote one; HIS 1205 *"your choice on the labels.  follow the existing format and style"* for the
6 hours, the 10% and the "more than 2" of rule #5, and the same format for rule #6's 5 and |1. The env override is W_FDM3_<NAME>, as in fdm3_knobs.py.
An off-ruled run raises at import unless W_FDM3_EXPERIMENT=1.
"""
import os
import sys

EXPERIMENT = os.environ.get('W_FDM3_EXPERIMENT', '0') == '1'


def _knob(name, default, cast=float):
    return cast(os.environ.get('W_FDM3_' + name, str(default)))


#   rule #2: *"if the vote tally is negative at the checkpoint, walk forward and retest on each 5s bar for
#   {knob:90,'fdm3-post-cp-vote-retest'} seconds"* - on the 30 s rows the pages print (his 1205 "ignore my 5s requirement")
#   HIS 1207 *"allow a 120s offset and rewalk both the long and short trades"*: 90 -> 120 (MINE: the forward retest, the +120 his
#   1204 hand row 2026-08-29 16:55:00 prints in column B; the 90 s lookback, LOOKBACK_S in the walk driver, is unchanged)
POST_CP_VOTE_RETEST = _knob('POST_CP_VOTE_RETEST', 120, int)         # his `fdm3-post-cp-vote-retest`, seconds
#   rule #4: *"lets add that as a formal rule now.  I think the allowed gap is too small - make it 120s"*
MIN_CP_SEPARATION = _knob('MIN_CP_SEPARATION', 120, int)             # `fdm3-min-cp-separation`, seconds
#   rule #5: *"if more than {knob:15,'fdm3-large-diff-min-lines'} lines across ltf and htf show a diff that is >
#   {knob:12,'fdm3-large-diff-min-diff'} in a single row"* / *"-lookback 6 hours to hunt for row-pairs that are have the
#   same min/max/mean (+/-10% tolerance)"* / *"-if more than 2 matches are found in the 6 hour lookback"* /
#   *"--the diff is not abnormal"*; the delay *"for {knob:3,'fdm3-fifo-vote-delay'} minutes"*
LARGE_DIFF_MIN_LINES = _knob('LARGE_DIFF_MIN_LINES', 15, int)        # his `fdm3-large-diff-min-lines`, lines (more than)
LARGE_DIFF_MIN_DIFF = _knob('LARGE_DIFF_MIN_DIFF', 12, int)          # his `fdm3-large-diff-min-diff`, r points (more than)
LARGE_DIFF_LOOKBACK = _knob('LARGE_DIFF_LOOKBACK', 6.0)              # `fdm3-large-diff-lookback`, hours
LARGE_DIFF_MATCH_TOLERANCE = _knob('LARGE_DIFF_MATCH_TOLERANCE', 10.0)   # `fdm3-large-diff-match-tolerance`, % each side
LARGE_DIFF_MIN_MATCHES = _knob('LARGE_DIFF_MIN_MATCHES', 2, int)     # `fdm3-large-diff-min-matches`, row-pairs (more than)
FIFO_VOTE_DELAY = _knob('FIFO_VOTE_DELAY', 3.0)                      # his `fdm3-fifo-vote-delay`, minutes
#   rule #6: *"IF >=5 HTF low lines are printing {last-val}|1 or {last-val}|2"* / *"-walk to the next checkpoint"*, then
#   *"restrict rule 6:  drop the |2 qualifier"*. The htf cell's top line (fdm3-r-extremum) on ws20..ws29 - since his 1206
#   *"switch 8793 /8796 to the RSI top line build"* {RSI}|{count of 1-minute rows since it last reset}. HIS 1206 *"rule 6 should be
#   a voter"*: no longer a gate - the voter in column H of 'the walk', weight 10 (the sheet's row 2), -1 when it holds
HTF_LOW_EXTREMUM_COUNT = _knob('HTF_LOW_EXTREMUM_COUNT', 5, int)     # `fdm3-htf-low-extremum-count`, lines (at least)
HTF_LOW_EXTREMUM_MINUTES = _knob('HTF_LOW_EXTREMUM_MINUTES', 1, int) # `fdm3-htf-low-extremum-minutes`, the |minutes printed
#   the divpm r diff voters (htf lo ws20-29, ltf lo ws3-7, ltf hi ws8-15): a +0 cell. HIS 1206 *"if there are more cells in
#   the previous row that are printing positive diff values ... than negativce diff values ... (when compared against the
#   current rows cells), then +0 on the current row means downward"* / *"if there are more cells in the previous row that
#   carry a negative diff, versus the count of  positive diff cells in the same row, then +0 on the current row means
#   updward"*, *"I was looking at the previous row on ltf (11:50:30)"*: the row directly above (ltf 30 s, htf 1 minute);
#   line by line, a line whose previous cell is above its current cell counts for down, below for up; +0 reads down (under
#   0) when the down lines outnumber the up lines. 0 = the pre-1206 read, +0 never under 0 (the control run)
DIVPM_PLUS0_READ = _knob('DIVPM_PLUS0_READ', 1, int)                 # 1 his 1206 line-by-line read, 0 +0 never under 0
#   a tie (as many lines up as down, 0 and 0 included): HIS 1206 *"I don't know - can you find me 3 examples?"*, then
#   *"re the tie - flip a coin.  if it proves to be wrong, then we'll pick it up as we walk"* - my pick: 0, +0 not under 0
#   (the read the sheet already carried). Under test, not ruled by his eye
DIVPM_PLUS0_TIE_DOWN = _knob('DIVPM_PLUS0_TIE_DOWN', 0, int)         # 0 a tie leaves +0 not under 0, 1 a tie reads down
#   the ws5/ws10/geq30 combo - a gated DIV/PM row becomes a checkpoint. HIS 1206 *"the key requirement this mech needs to
#   override the checkpoint's gates:"* / *"-ws5 and ws10 are oob on the trade's side at or after the last checkpoint
#   (0549)"* / *"-at least one geq30 line has reversed, following the ws5 and ws10 reversals"*, *"I'm fine with an
#   ex-23-fence for the line to reverse in"*, *"the reversal is based on the raw per-row r line values between the 0549 cp
#   and the 0615 cp"* / *"geq30 line goes further away from 50 after the first cp, before reversing"*, *"this checkpoint
#   conversion is one-use only, I think"*. Fences: one knob = the low side, the high side is 100 - knob (his 1205 standard)
CP_COMBO_OVERRIDE = _knob('CP_COMBO_OVERRIDE', 1, int)               # `fdm3-cp-combo-override`, 1 on, 0 off (the control)
CP_COMBO_LTF_FENCE = _knob('CP_COMBO_LTF_FENCE', 15.0)               # `fdm3-cp-combo-ltf-fence`, ws5 / ws10 oob, r points
CP_COMBO_GEQ30_FENCE = _knob('CP_COMBO_GEQ30_FENCE', 23.0)           # `fdm3-cp-combo-geq30-fence`, the geq30 line, r points
CP_COMBO_USES = _knob('CP_COMBO_USES', 1, int)                       # `fdm3-cp-combo-uses`, conversions per last checkpoint
#   HIS 1207 *"enforce conversions on the first div/pm row only"*: the conversion can land only on the FIRST DIV/PM row after
#   the last checkpoint rules #1/#3 made (MINE: the first one served, whether or not rule #4 then skips it - on 08-29..09-01
#   both sides give the same rows read either way)
CP_COMBO_FIRST_ROW_ONLY = _knob('CP_COMBO_FIRST_ROW_ONLY', 1, int)   # `fdm3-cp-combo-first-row-only`
#   HIS 1207 *"for the ~duplicates, retain the highest summed vote data"* (his context: *"in the realworld, the rows will accumulate
#   votes only until the sum passes a (not yet set) threshold"*): two rows of one trade on one time (a checkpoint's +120 row and
#   the next checkpoint's own row) -> only the one with the higher summed vote prints (the sheet's summed vote, rules WIP in).
#   MINE: a tie keeps the EARLIER checkpoint's row - rule #4's "the first of a close pair stands"; on 08-29..09-01 both ties
#   carry the same voters on both rows
SAME_TIME_KEEP_HIGHEST = _knob('SAME_TIME_KEEP_HIGHEST', 1, int)     # `fdm3-same-time-keep-highest` (MY name, his to rename)
#   HIS 1207 *"I want to see if the RSI transitions have a value to us"*: four columns, htf-lo / geq30 / ltf-lo / ltf-hi rsi
#   aligned (weight 2 each, on his sheet), read off the RSI top line (*"the rsi values (printed in row 1)"*) over *"the last 3
#   rows (3min for htf, 90s fo ltf)"*. *"if trade is short and rsi is mostly printing a downward plot for the band, over the
#   last 3 rows, print a -1"* / *"inverse is true for a LONG trade and rsi printing mostly upward"*.
#   MINE (shown to him 1207 as defaults, not ruled): the 3 rows = the row and the 2 above it; a line plots down when each of
#   the 3 is lower than the one above it (up: each higher); "mostly" = more than RSI_ALIGNED_MOST of the band's lines; a line
#   printing "-" in any of the 3 counts as neither and stays in the band's line count
RSI_ALIGNED_ROWS = _knob('RSI_ALIGNED_ROWS', 3, int)                 # `fdm3-rsi-aligned-rows` (MY name), rows of the page
RSI_ALIGNED_MOST = _knob('RSI_ALIGNED_MOST', 0.5)                    # `fdm3-rsi-aligned-most` (MY name), fraction, strictly more

#   HIS 1207 'mixed-geq30 + hband-r-rev' (weight 8 on his sheet), from his 2026-08-31 10:26:00 SHORT row: *"ws15 & ws10 are
#   pegged on target-side and ws1/ws2 are already leading (have left oob), AND >=1 geq30 last-1r-diff value (compared against
#   the r value) is supporting the direction of ws1/ws2"* + *"two lower htf lo lines behaving similarly to ws10/ws15.  add
#   that requirement to the mech"*. His 1207 answers: *"8 is good for ws10 and ws15.  oob is fine for the HTF lines"*,
#   *"I don't think we need a min hold"* (read at the row), any 2 of ws20-29 (his 3 B), ws1 AND ws2 out of the oob (his 4 A).
#   MINE: strict fences (as gate 2 / the ex-8/92 checkpoint); oob = 15/85 (as 'ws5/10/15 sameside oob'); out of it = r at or
#   past 15 (85 LONG); the geq30 diff is the 'if any geq30: last 1r diff' read, and a +0 points neither way; LONG mirrored
MGH_PEG_FENCE = _knob('MGH_PEG_FENCE', 8.0)                          # `fdm3-mixed-geq30-peg-fence` (MY name), r, low side; LONG 100 - it
MGH_HTF_LO_MIN = _knob('MGH_HTF_LO_MIN', 2, int)                     # `fdm3-mixed-geq30-htf-lo-min` (MY name), lines of ws20-29, at least
MGH_GEQ30_MIN = _knob('MGH_GEQ30_MIN', 1, int)                       # `fdm3-mixed-geq30-geq30-min` (MY name), geq30 lines, at least

#   HIS 1207 'dp-honor-htf-1r-rev', from his 2026-09-01 09:32:00 SHORT DIV/PM row: *"if the (last of the three-latest-ws1r)
#   flips to a new value between divpm rows, eg 0914"* / *"keep walking"* / *"if the walk reaches a div/pm row that is not a
#   checkpoint"* / *"if the "htf lo: last 1r diff" and ""htf lo: divpm r diff" values are higher than the previous
#   checkpoint"* / *"convert the div/pm row to a checkpoint"*. His 1207 answers: *"use the sameside line for calculations (the
#   same logic as the current mech that produces the last 1r diff values)"*; *"the conversion has immediate impact: at the
#   conversion, insert the row in the spreadsheet and sum the votes"*.
#   MINE (structural, stated to him): the change is read on the lines and rows 'htf lo: last 1r diff' reads (ws20-29, the
#   sameside last value, the 8796 row holding the time), any line; at or before the DIV/PM row, after the last checkpoint of
#   any kind; both values strictly higher than that checkpoint's own (offset 0) read; rule #4 applies; the combo is tried
#   first; the row is a checkpoint like the combo's (rule #5 and the voters as every checkpoint), EXCEPT its sheet row is the
#   DIV/PM row, offset 0, with the vote there - no 90 s before, no rule #2 retest after (his *"at the conversion, insert the row"*; his 2026-12-08
#   *"how can that print "after the conversion:"?"* caught my rule #2 move)
DP_HONOR = _knob('DP_HONOR', 1, int)                                 # `fdm3-dp-honor-htf-1r-rev`, 1 on, 0 off (the control)
DP_HONOR_EVERY = _knob('DP_HONOR_EVERY', 0, int)                     # `fdm3-dp-honor-every` (MY name), 1 every gated DIV/PM row after the change, 0 the first one only
#   HIS 2026-12-08 *"what I'm looking for is the most strict/most restrictive mech that produces my example, then we can apply
#   that mech to the walk"*: the readings of his words that can be made stricter, each a knob. HIS 1208 *"yes thanks"* to the
#   strictest of the 16 that keeps 2026-09-01 09:32:00 SHORT: EVERY 0, LINES 1, USES 1, REF 0 (LONG 30 / SHORT 34 on 0829-0903)
DP_HONOR_LINES = _knob('DP_HONOR_LINES', 1, int)                     # `fdm3-dp-honor-lines` (MY name), 0 any of ws20-29 changes, 1 every one with a value
DP_HONOR_USES = _knob('DP_HONOR_USES', 1, int)                       # `fdm3-dp-honor-uses` (MY name), 0 one per change, N at most N per #1/#3 checkpoint
DP_HONOR_MIN_D = _knob('DP_HONOR_MIN_D', 2, int)                     # `fdm3-dp-honor-min-d` (MY name), D cells on ws1-ws6 of the DIV/PM row, at least - his 1208 *"gate on a minimum of 2 `D`'s"*
DP_HONOR_REF = _knob('DP_HONOR_REF', 0, int)                         # `fdm3-dp-honor-ref` (MY name), 0 the last checkpoint of any kind, 1 the last #1/#3 one

RULED = {
    'POST_CP_VOTE_RETEST': (120, 'his `fdm3-post-cp-vote-retest` - seconds walked forward when the tally is negative; his 1207 *"allow a 120s offset"*'),
    'MIN_CP_SEPARATION': (120, 'his 1205 rule #4 *"make it 120s"* - a checkpoint closer to the one kept before it is not one'),
    'LARGE_DIFF_MIN_LINES': (15, 'his `fdm3-large-diff-min-lines` - more than this many lines over the diff below'),
    'LARGE_DIFF_MIN_DIFF': (12, 'his `fdm3-large-diff-min-diff` - a row-pair change over this, either sign'),
    'LARGE_DIFF_LOOKBACK': (6.0, 'his 1205 *"lookback 6 hours"* - the hunt for matching row-pairs'),
    'LARGE_DIFF_MATCH_TOLERANCE': (10.0, 'his 1205 *"+/-10% tolerance"* - on each of min, max and mean'),
    'LARGE_DIFF_MIN_MATCHES': (2, 'his 1205 *"if more than 2 matches are found"* - the diff is then not abnormal'),
    'FIFO_VOTE_DELAY': (3.0, 'his `fdm3-fifo-vote-delay` - minutes the vote waits after an abnormal large diff'),
    'HTF_LOW_EXTREMUM_COUNT': (5, 'his 1205 rule #6 *">=5 HTF low lines"* - at least this many of ws20..ws29'),
    'HTF_LOW_EXTREMUM_MINUTES': (1, 'his 1205 *"drop the |2 qualifier"* - the top line printing {value}|1'),
    'DIVPM_PLUS0_READ': (1, 'his 1206 +0 correction - +0 reads down when more lines fell from the row above than rose'),
    'CP_COMBO_OVERRIDE': (1, 'his 1206 - a gated DIV/PM row becomes a checkpoint when the ws5/ws10/geq30 combo holds'),
    'CP_COMBO_LTF_FENCE': (15.0, 'his 1206 *"ws5 and ws10 are oob on the trade\'s side"* - oob is 15/85'),
    'CP_COMBO_GEQ30_FENCE': (23.0, 'his 1206 *"I\'m fine with an ex-23-fence for the line to reverse in"* - 23/77'),
    'CP_COMBO_USES': (1, 'his 1206 *"this checkpoint conversion is one-use only, I think"* - per last checkpoint'),
    'CP_COMBO_FIRST_ROW_ONLY': (1, 'his 1207 *"enforce conversions on the first div/pm row only"*'),
    'SAME_TIME_KEEP_HIGHEST': (1, 'his 1207 *"for the ~duplicates, retain the highest summed vote data"*'),
    'RSI_ALIGNED_ROWS': (3, 'his 1207 *"the last 3 rows (3min for htf, 90s fo ltf)"*'),
    'RSI_ALIGNED_MOST': (0.5, 'his 1207 *"mostly"* - MINE more than half of the band\'s lines'),
    'MGH_PEG_FENCE': (8.0, 'his 1207 *"8 is good for ws10 and ws15"* - under 8 SHORT / over 92 LONG'),
    'MGH_HTF_LO_MIN': (2, 'his 1207 *"two lower htf lo lines"*, any 2 of ws20-29 (his 3 B), in the oob (*"oob is fine for the HTF lines"*)'),
    'MGH_GEQ30_MIN': (1, 'his 1207 *">=1 geq30 last-1r-diff value"*'),
    'DP_HONOR': (1, 'his 1207 \'dp-honor-htf-1r-rev\' - a gated DIV/PM row after a sameside last-value change becomes a checkpoint when both htf lo diffs are higher than the last checkpoint\'s'),
    'DP_HONOR_LINES': (1, 'his 1208 *"yes thanks"* to the strictest version - every one of ws20-29 with a value on both rows changes its sameside last value'),
    'DP_HONOR_USES': (1, 'his 1208 *"yes thanks"* to the strictest version - at most 1 conversion per checkpoint rules #1/#3 made'),
    'DP_HONOR_REF': (0, 'his 1208 *"yes thanks"* to the strictest version - the two values must beat the last checkpoint of any kind'),
    'DP_HONOR_MIN_D': (2, 'his 1208 *"gate on a minimum of 2 `D`\'s"* - the DIV/PM row needs at least 2 D on ws1-ws6 to be converted; a gated row still counts as the DIV/PM row after the change'),
    'DP_HONOR_EVERY': (0, 'his 1208 *"yes thanks"* to the strictest version - only the first DIV/PM row after the change is tested'),
    'DIVPM_PLUS0_TIE_DOWN': (0, 'his 1206 "flip a coin" on a tie - my pick, +0 not under 0; revisit as the walk shows'),
}


def live():
    """-> [(name, value)], every knob this module reads. A report prints these beside its rows."""
    return [(k, globals()[k]) for k in sorted(RULED)]


def check(out=None):
    """THE RULED CHECK. Refuses an off-ruled run unless W_FDM3_EXPERIMENT=1. Called at import."""
    out = out or sys.stderr
    off = [(k, globals()[k], v, why) for k, (v, why) in RULED.items() if globals()[k] != v]
    if not off:
        return True
    msg = '; '.join('%s is %r, ruled %r (%s)' % (k, got, want, why) for k, got, want, why in off)
    if not EXPERIMENT:
        raise RuntimeError('OFF-RULED fdm3 walk run refused. ' + msg
                           + '. Set W_FDM3_EXPERIMENT=1 to run it as an experiment.')
    out.write('# W_FDM3_EXPERIMENT=1 - THIS IS NOT THE MACHINE. %d walk knob(s) off the bank: %s\n' % (len(off), msg))
    return False


RULED_OK = check()

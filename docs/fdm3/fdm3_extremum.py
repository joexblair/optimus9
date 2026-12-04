"""`fdm3-r-extremum` - the high / low extremum and the minutes since it - HIS 1129, the row that replaces up|dn on
fdm3-ltf-oracle (8793) and fdm3-htf-oracle (8796), the cell's top line.

HIS 1204 NAME: `fdm3-r-extremum`, his *"your naming picks are good 🙏🏻 formalise them both"*.

HIS WORDS 2026-11-29: *"replace the 'up|dn' line in both oracle and htf-oracle with a new mech"* / *"for each cell, for a
long trade, print the high extremum before the row. for a short trade, print the low extremum  (0dp)"* / *"retain the
white font. reduce the size if needed, to fit the additional characters"* / his example *"at 09-03 0743 on ws10, LONG
trade / --the extremum was 81.7 at 0647"* / *"optimisation for the realtime walk:  tag each line with its latest min and
max extrema, using 50 as the pivot. eg, if a line is printing under 50 then store the minimum value for that line"*.
Then *"replace velocity with raw minutes"*: the label is the extremum | the minutes from its row to this row - his
example prints 82|56. And *"keep the tags out of the line cache"*: this module is their one home.

HIS ANSWERS 2026-11-29:
    the pokes    a 10-row hold on the 50 cross, removed at his 1202 (below)
    exactly 50   *"Keep the last side"* - a row printing 50.0 is on the side its previous row was on
    the values   *"Printed 1-dp values"* - the r line the cell prints (the b9's read, x 10 as an int)

THE WALK, one pass forward over a line's rows, each row printing the tags as they stood BEFORE it:
    side        above 50 / below 50 / a 50.0 row keeps the side of the row before it; a row with no value is skipped
                (it neither starts nor ends a stretch)
    the tags    hi = the latest above-50 stretch's highest value and its row; lo = the latest below-50 stretch's
                lowest. A new stretch's tag starts on its cross row; while the stretch lasts its tag keeps updating
    a tie       the later row (his 56 minutes: 81.7 prints at 06:40:30, 06:46:30 and 06:47:00, and he took 06:47:00)
    the label   a LONG row (target-side HIGH) prints hi, a SHORT row (LOW) prints lo: the value at 0 dp (half up, as the
                page's toFixed) | the raw minutes = the rows from the tag's row to this row x the row's seconds / 60,
                unrounded (56.5 on a 30 s row). No tag yet, or no value on this row: '-'
MINE (structural): the module and its names, the skipped no-value row, the rounding direction on an exact half, the
byte layout (ext 255 = none, the rows back as a uint16, 65535 = none: the largest on the tape at his 1202 rule is
2,655 rows on fdm3-oracle, 1,454 on fdm3-htf-oracle).

HIS 1201 *"currently, the top line (latest-extreme/time) resets the "latest-extreme" when ws{TF}r crosses 50.  now, it
will reset when ws{TF}Mage crosses 50"*, his answer *"Cell Mage, 10-row hold"*: the SIDE of each row is now the Mage that
paints the cell (the emerging ws{TF}Mage at the row's print bar, HIS 1118), not the r line. The tags still hold the r
line's own high and low - the highest r of the latest stretch with the Mage over 50, the lowest of the latest
with it under 50. Everything else in the walk is as above: a Mage of exactly 50.00 keeping the last side, ties to the
later row. A row whose Mage or r has no value is skipped (MINE, the 1129 rule on the two reads).

HIS 1202 *"instead of per-TF, now all lines >=15 will reset when ws15Mage crosses 50 (same logic, different trigger)"* and
*"remove the 10 row dwell"*, his answer *"Every line"*: a line of 15 minutes or more (ws15 .. ws240, qws120, qws240) takes
its stretches from ws15's cell Mage (RESET_TF), a shorter line (g15, g30, ws1 .. ws14) from its own; on every line a
cross of 50 starts the new stretch on its first row.
"""
import numpy as np

NONE10 = -32768          # the r line's own "no value" (x 10 int16)
EXT_NONE = 255
BACK_NONE = 65535
P50 = 500                # 50.0 x 10
SIDE_NONE = 9            # HIS 1201 a row whose Mage has no value: skipped, like a row with no r
RESET_TF = 15            # HIS 1202 a line of this many minutes or more resets on ws{RESET_TF}Mage, not its own


def mage_side(mage):
    """HIS 1201 the side each row is on: the cell Mage against 50. -> int8 per row: +1 over 50.00, -1 under, 0 exactly
    50.00 (keeps the last side), SIDE_NONE no value. The same test as the cell's green / red paint (HIS 1118)."""
    m = np.asarray(mage, float)
    with np.errstate(invalid='ignore'):
        return np.where(~np.isfinite(m), SIDE_NONE, np.where(m > 50.0, 1, np.where(m < 50.0, -1, 0))).astype(np.int8)


def reset_tf(tf_min):
    """HIS 1202 -> the TF (minutes) whose cell Mage sets a line's stretches: RESET_TF for a line of RESET_TF minutes or
    more, None for a shorter line (its own Mage)."""
    return RESET_TF if float(tf_min) >= RESET_TF else None


def walk(r10, side):
    """r10: one line's r per row, x 10 ints (NONE10 = none). side: per row, mage_side() - HIS 1201 the Mage sets the
    stretches (HIS 1202 ws15's on a line of 15 minutes or more).
    -> (hi_v, hi_i, lo_v, lo_i): per row, the tags as they stood BEFORE the row (value x 10, row index; -1 = none)."""
    v = np.asarray(r10, np.int64)
    sd = np.asarray(side, np.int64)
    n = len(v)
    assert len(sd) == n, (len(sd), n)
    assert set(np.unique(sd).tolist()) <= {-1, 0, 1, SIDE_NONE}, 'a side is +1, -1, 0 (exactly 50) or none'
    hi_v = np.full(n, -1, np.int64); hi_i = np.full(n, -1, np.int64)
    lo_v = np.full(n, -1, np.int64); lo_i = np.full(n, -1, np.int64)
    conf = 0                       # the side of the last row with a value (a 50.00 row keeps it), 0 none yet
    hv, hix, lv, lix = -1, -1, -1, -1
    for i in range(n):
        hi_v[i], hi_i[i], lo_v[i], lo_i[i] = hv, hix, lv, lix
        x = int(v[i])
        m = int(sd[i])
        if x == NONE10 or m == SIDE_NONE:
            continue
        s = m if m != 0 else conf
        if s == 0:
            continue
        if s != conf:              # HIS 1202 no dwell: the cross row starts the new stretch's tag
            conf = s
            if s > 0:
                hv, hix = x, i
            else:
                lv, lix = x, i
        elif s > 0:
            if x >= hv:
                hv, hix = x, i
        elif x <= lv:
            lv, lix = x, i
    return hi_v, hi_i, lo_v, lo_i


def label(r10, tags, side):
    """-> (ext, back) per row for the row's trade side: ext uint8 (the tag at 0 dp, EXT_NONE none), back uint16 (rows
    from the tag's row to this row, BACK_NONE none). side: +1 LONG (the high tag), -1 SHORT (the low), 0 neither."""
    v = np.asarray(r10, np.int64)
    hi_v, hi_i, lo_v, lo_i = tags
    sd = np.asarray(side)
    tv = np.where(sd > 0, hi_v, np.where(sd < 0, lo_v, -1))
    ti = np.where(sd > 0, hi_i, np.where(sd < 0, lo_i, -1))
    ok = (ti >= 0) & (v != NONE10)
    ext = np.full(len(v), EXT_NONE, np.uint8)
    ext[ok] = ((tv[ok] + 5) // 10).astype(np.uint8)              # x 10 -> 0 dp, half up
    n = np.arange(len(v)) - ti
    assert (n[ok] > 0).all(), 'a tag on its own row'
    assert (n[ok] < BACK_NONE).all(), 'a tag more rows back than a uint16 holds'
    back = np.full(len(v), BACK_NONE, np.uint16)
    back[ok] = n[ok].astype(np.uint16)
    return ext, back


def text(ext, back, row_s):
    """the label one cell prints, as the page's JS writes it: the extremum | the raw minutes."""
    if int(ext) == EXT_NONE or int(back) == BACK_NONE:
        return '-'
    m = int(back) * float(row_s) / 60.0
    return '%d|%s' % (int(ext), ('%d' % m) if m == int(m) else ('%g' % m))

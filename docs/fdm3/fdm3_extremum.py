"""The high / low extremum and the minutes since it - HIS 1129, the row that replaces up|dn on fdm3-oracle (8793) and
fdm3-htf-oracle (8796).

HIS WORDS 2026-11-29: *"replace the 'up|dn' line in both oracle and htf-oracle with a new mech"* / *"for each cell, for a
long trade, print the high extremum before the row. for a short trade, print the low extremum  (0dp)"* / *"retain the
white font. reduce the size if needed, to fit the additional characters"* / his example *"at 09-03 0743 on ws10, LONG
trade / --the extremum was 81.7 at 0647"* / *"optimisation for the realtime walk:  tag each line with its latest min and
max extrema, using 50 as the pivot. eg, if a line is printing under 50 then store the minimum value for that line"*.
Then *"replace velocity with raw minutes"*: the label is the extremum | the minutes from its row to this row - his
example prints 82|56. And *"keep the tags out of the line cache"*: this module is their one home.

HIS ANSWERS 2026-11-29:
    the pokes    *"hold 10 rows.  this might not scale when we consider a ws60 cell, so there needs to be a way to handle
                 the HTF cases.  let's use a static 10 for now and review before building further"* - a cross of 50
                 starts a new high or low only once the line has stayed on the new side for 10 rows (fdm3 knob
                 EXT_HOLD: 10 rows = 300 s on 8793's 30 s rows, 600 s on 8796's 60 s rows)
    exactly 50   *"Keep the last side"* - a row printing 50.0 is on the side its previous row was on
    the values   *"Printed 1-dp values"* - the r line the cell prints (the b9's read, x 10 as an int)

THE WALK, one pass forward over a line's rows, each row printing the tags as they stood BEFORE it:
    side        above 50 / below 50 / a 50.0 row keeps the side of the row before it; a row with no value is skipped
                (it neither holds nor breaks a run)
    confirmed   the side the line holds. A run of rows on the other side becomes the confirmed side on its HOLD-th row
    the tags    hi = the latest confirmed above-50 stretch's highest value and its row; lo = the latest confirmed
                below-50 stretch's lowest. A new stretch's tag starts from the run's own rows, its cross row included.
                While a stretch is the confirmed side its tag keeps updating; a poke to the other side that does not
                hold leaves both tags as they were
    a tie       the later row (his 56 minutes: 81.7 prints at 06:40:30, 06:46:30 and 06:47:00, and he took 06:47:00)
    the label   a LONG row (target-side HIGH) prints hi, a SHORT row (LOW) prints lo: the value at 0 dp (half up, as the
                page's toFixed) | the raw minutes = the rows from the tag's row to this row x the row's seconds / 60,
                unrounded (56.5 on a 30 s row). No tag yet, or no value on this row: '-'
MINE (structural): the module and its names, the skipped no-value row, the rounding direction on an exact half, the
byte layout (ext 255 = none, the rows back as a uint16, 65535 = none: the largest on the tape is 9,084).

HIS 1201 *"currently, the top line (latest-extreme/time) resets the "latest-extreme" when ws{TF}r crosses 50.  now, it
will reset when ws{TF}Mage crosses 50"*, his answer *"Cell Mage, 10-row hold"*: the SIDE of each row is now the Mage that
paints the cell (the emerging ws{TF}Mage at the row's print bar, HIS 1118), not the r line. The tags still hold the r
line's own high and low - the highest r of the latest confirmed stretch with the Mage over 50, the lowest of the latest
with it under 50. Everything else in the walk is as above: the 10-row hold, a Mage of exactly 50.00 keeping the last
side, ties to the later row. A row whose Mage or r has no value is skipped (MINE, the 1129 rule on the two reads).
"""
import numpy as np

NONE10 = -32768          # the r line's own "no value" (x 10 int16)
EXT_NONE = 255
BACK_NONE = 65535
P50 = 500                # 50.0 x 10
SIDE_NONE = 9            # HIS 1201 a row whose Mage has no value: skipped, like a row with no r


def mage_side(mage):
    """HIS 1201 the side each row is on: the cell Mage against 50. -> int8 per row: +1 over 50.00, -1 under, 0 exactly
    50.00 (keeps the last side), SIDE_NONE no value. The same test as the cell's green / red paint (HIS 1118)."""
    m = np.asarray(mage, float)
    with np.errstate(invalid='ignore'):
        return np.where(~np.isfinite(m), SIDE_NONE, np.where(m > 50.0, 1, np.where(m < 50.0, -1, 0))).astype(np.int8)


def walk(r10, side, hold):
    """r10: one line's r per row, x 10 ints (NONE10 = none). side: per row, mage_side() - HIS 1201 the Mage sets the
    stretches. hold: rows a cross must hold.
    -> (hi_v, hi_i, lo_v, lo_i): per row, the tags as they stood BEFORE the row (value x 10, row index; -1 = none)."""
    v = np.asarray(r10, np.int64)
    sd = np.asarray(side, np.int64)
    n = len(v)
    assert len(sd) == n, (len(sd), n)
    assert set(np.unique(sd).tolist()) <= {-1, 0, 1, SIDE_NONE}, 'a side is +1, -1, 0 (exactly 50) or none'
    hold = int(hold)
    assert hold >= 1, hold
    hi_v = np.full(n, -1, np.int64); hi_i = np.full(n, -1, np.int64)
    lo_v = np.full(n, -1, np.int64); lo_i = np.full(n, -1, np.int64)
    conf = 0                       # the confirmed side: +1 above, -1 below, 0 none yet
    last = 0                       # the side of the last row with a value (a 50.0 row keeps it)
    rs, rn, rv, ri = 0, 0, 0, -1   # the run on the other side: its side, length, extremum value and row
    hv, hix, lv, lix = -1, -1, -1, -1
    for i in range(n):
        hi_v[i], hi_i[i], lo_v[i], lo_i[i] = hv, hix, lv, lix
        x = int(v[i])
        m = int(sd[i])
        if x == NONE10 or m == SIDE_NONE:
            continue
        s = m if m != 0 else last
        if s == 0:
            continue
        last = s
        if s == conf:
            rs, rn = 0, 0
            if s > 0:
                if x >= hv:
                    hv, hix = x, i
            elif x <= lv:
                lv, lix = x, i
            continue
        if s == rs:
            rn += 1
            if (s > 0 and x >= rv) or (s < 0 and x <= rv):
                rv, ri = x, i
        else:
            rs, rn, rv, ri = s, 1, x, i
        if rn >= hold:
            conf = s
            if s > 0:
                hv, hix = rv, ri
            else:
                lv, lix = rv, ri
            rs, rn = 0, 0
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

"""`fdm3-r-extremum` - the cell's top line on fdm3-ltf-oracle (8793) and fdm3-htf-oracle (8796): the RSI under the
line's r and the count of rows since the last extreme printed.

HIS 1204 NAME: `fdm3-r-extremum`, his *"your naming picks are good 🙏🏻 formalise them both"*.

HIS WORDS 2026-12-05: *"we can augment the top line data using the stoch rsi line's rsi values, which will give us the
precision we need to target the market's peaks and troughs"* / *"we'll update the top row for both ltf and htf oracle"* /
*"the row's new text will print the rsi augmentation, and the "bars since last extreme was printed""* / *"the count will
reset to 1 only when a higher (for long, lower for short) rsi value prints, using 2dp"*, his ws20 example
*"1842 87.32|1 1843 88.5|1 1844 89.11|1 1845 90.38|1 1846 89.68|2 1847 89.27|3 1848 89.38|1 1849 89.25|2"*.
HIS ANSWERS 2026-12-05:
    higher than  *"higher than what? the row before"*
    the read     *"which ever prints earliest, so long as it's a secured value"* - the RSI at the bar the row's r line
                 reads (the page's x:25 / x:55 closed-30 s read, HIS 1122), so the value can never change after it prints
    the reset    *"I think we still need the reset process"*, then *"use C"*: the side the existing process reads -
                 the cell Mage against 50 (HIS 1201), ws15's on a line of 15 minutes or more (HIS 1202), no dwell, a
                 Mage of exactly 50.00 keeping the last side - with the count moving only on the trade's side

THE WALK, one pass forward over a line's rows, per trade side (LONG counts on the over-50 side and higher RSI, SHORT on
the under-50 side and lower RSI):
    on the trade's side   the count is 1 on the row the side crosses onto the trade's side, and on a row whose RSI
                          (2 dp) is higher (LONG) / lower (SHORT) than the row before's; on any other row it is the
                          row before's count + 1. Equal at 2 dp is not higher
    on the other side     no reset: the count keeps growing by 1 a row, until the next cross onto the trade's side
    no count yet          before the first row on the trade's side the cell prints '-'
    the label             the row's own RSI at 2 dp (trailing zeros dropped, as his "88.5") | the count. A row with no
                          trade side prints '-'
MINE (structural): the module's functions and names, the 2 dp rounding (half up, as an int x 100), the byte layout
(RSI x 100 as a uint16, the count as a uint16, 65535 = none in both), and the asserts that a line's missing values sit
only before its first value (so the walk never meets a gap).
"""
import numpy as np

NONE = 65535             # a uint16 with no value: the RSI or the count
SIDE_NONE = 9            # HIS 1201 a row whose Mage has no value
RESET_TF = 15            # HIS 1202 a line of this many minutes or more resets on ws{RESET_TF}Mage, not its own


def mage_side(mage):
    """HIS 1201 the side each row is on: the cell Mage against 50. -> int8 per row: +1 over 50.00, -1 under, 0 exactly
    50.00 (keeps the last side), SIDE_NONE no value. The same test as the cell's green / red paint (HIS 1118)."""
    m = np.asarray(mage, float)
    with np.errstate(invalid='ignore'):
        return np.where(~np.isfinite(m), SIDE_NONE, np.where(m > 50.0, 1, np.where(m < 50.0, -1, 0))).astype(np.int8)


def reset_tf(tf_min):
    """HIS 1202 -> the TF (minutes) whose cell Mage sets a line's sides: RESET_TF for a line of RESET_TF minutes or
    more, None for a shorter line (its own Mage)."""
    return RESET_TF if float(tf_min) >= RESET_TF else None


def rsi100(rsi):
    """The RSI per row at 2 dp, as an int x 100 (half up). -> uint16 per row, NONE where the RSI has no value."""
    r = np.asarray(rsi, float)
    ok = np.isfinite(r)
    assert ((r[ok] >= 0.0) & (r[ok] <= 100.0)).all(), 'an RSI outside 0..100'
    out = np.full(len(r), NONE, np.uint16)
    out[ok] = np.floor(r[ok] * 100.0 + 0.5).astype(np.uint16)
    return out


def _prefix_only(bad, what):
    """INVARIANT: the rows with no value are a run at the start, so the walk never meets a gap."""
    k = int(np.argmin(bad)) if not bad.all() else len(bad)
    assert not bad[k:].any(), '%s has no value on a row after its first value' % what


def walk(v100, side, trade):
    """v100: rsi100() per row. side: mage_side() per row. trade: +1 LONG, -1 SHORT.
    -> uint16 per row: the count (1 = this row reset it), NONE before the first row on the trade's side."""
    v = np.asarray(v100, np.int64)
    sd = np.asarray(side, np.int64)
    n = len(v)
    assert len(sd) == n, (len(sd), n)
    assert trade in (1, -1), trade
    assert set(np.unique(sd).tolist()) <= {-1, 0, 1, SIDE_NONE}, 'a side is +1, -1, 0 (exactly 50) or none'
    _prefix_only(v == NONE, 'the RSI')
    _prefix_only(sd == SIDE_NONE, 'the Mage')
    out = np.full(n, NONE, np.uint16)
    conf, cnt, prev = 0, 0, -1     # the last side (a 50.00 row keeps it), the count (0 none yet), the row before's RSI
    for i in range(n):
        x, m = int(v[i]), int(sd[i])
        if x == NONE or m == SIDE_NONE:
            continue
        s = m if m != 0 else conf
        cross = s != conf
        conf = s
        if s == trade:
            more = prev >= 0 and (x > prev if trade > 0 else x < prev)
            cnt = 1 if (cross or more or cnt == 0) else cnt + 1
        elif cnt:
            cnt += 1
        prev = x
        if cnt:
            assert cnt < NONE, 'a count larger than a uint16 holds'
            out[i] = cnt
    return out


def label(v100, counts, side):
    """-> (rsi, count) per row for the row's trade side, both uint16 (NONE prints '-'). counts: {+1: walk LONG,
    -1: walk SHORT}. side: +1 LONG, -1 SHORT, 0 no trade."""
    v = np.asarray(v100, np.uint16)
    sd = np.asarray(side)
    c = np.where(sd > 0, counts[1], np.where(sd < 0, counts[-1], NONE)).astype(np.uint16)
    rs = np.where(c == NONE, NONE, v).astype(np.uint16)
    return rs, np.where(rs == NONE, NONE, c).astype(np.uint16)


def text(rs, cnt):
    """the label one cell prints, as the page's JS writes it: the RSI at 2 dp, trailing zeros dropped | the count."""
    if int(rs) == NONE or int(cnt) == NONE:
        return '-'
    return '%s|%d' % (('%.2f' % (int(rs) / 100.0)).rstrip('0').rstrip('.'), int(cnt))

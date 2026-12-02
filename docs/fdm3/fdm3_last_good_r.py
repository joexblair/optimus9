"""fdm3-last-good-r - HIS 1201, the lines under the r line and above TO/AW on fdm3-oracle (8793) and fdm3-htf-oracle (8796):
two three-value lines built from the last ws1 AW(exf) events of the row's own trade and of the opposing trade.

HIS WORDS 2026-12-01, the second idea, after the {value}|{minutes} line on 8797: *"instead of {value}|{delay}, the line will
now follow this double-lined format: / line1:"{sameside-3rd-to-last value}|{sameside-2nd-to-last-value}|{sameside-last-value}"
/ line2:"{counterside-3rd-to-last value}|{counterside-2nd-to-last-value}|{counterside-last-value}" / --the font will be
reduced to the same size as the AW/TO line / --the values remain 0 dp / --the counterside line will use a blue font that is
not bright, and contrasts well against both the grren and red backgrounds (for easy viewing) / to build the two
three-value-lines, you'll need the timestamps of the last 3 sameside ws1 AW(exf) events, and the last 3 counterside ws1
AW(exf) events / -the AW(exf) events will be separated by ws1r crossing 50 / -the correct "ws1 AW(exf)" event timestamp to
capture is the last event before ws1r crosses 50.  there is no wob on the 50 cross / -the counter-side AW(exf) events will
be collected from the opposing trade's events"*, and his example, a SHORT ws10 at 2026-09-01 02:40:30: *"02:40:30 is a
sameside AW(exf), and is not a candidate for the three required timestamps.  02:40:30 will become a candidate when ws1r has
crossed over then under 50 (for our SHORT example) at 02:57.  if the example was a LONG trade, then the cross would be
"under then over 50""*, sameside 01:15:30, 01:28, 01:56 -> "55|41|24", counterside 01:19:30, 01:41, 02:27:30 -> "57|28|23".

HIS ANSWERS 2026-12-01:
    the event    *"Any entry into AW(exf)"* - an oracle row whose ws1 cell prints AW(exf) where the row before printed
                 anything else (TO(exf), TO(inf), AW(inf), -(exf), -(inf) or blank)
    the pages    *"both oracle and htf-oracle will use this mech.  htf-oracle will calculate the same ws1 data as oracle,
                 but it will not print a ws1 column"* - the ws1 data is oracle's, on oracle's 30 s rows, on both pages
    htf value    *"The htf row holding it"* - each cell prints the r its own line prints on the page row whose slot holds
                 the event's oracle row (on oracle that is the event row itself)

THE MECH, as his words and his example read:
    ws1 data     per oracle row (30 s), on each trade: does the ws1 cell print AW(exf); and the printed ws1r (the grey r
                 line, 1 dp)
    stretches    ws1r over 50 / under 50 - *"no wob on the 50 cross"*: a cross is the first row on the other side
    a capture    per stretch and per trade, the last entry into AW(exf) - *"the last event before ws1r crosses 50"*
    joining      on a SHORT row both lists move when ws1r crosses from over 50 to under 50 (his *"02:40:30 will become a
                 candidate when ws1r has crossed over then under 50 (for our SHORT example) at 02:57"*), on a LONG row
                 from under to over. A capture joins on the first such cross after it.
                 His counterside list at 02:40:30 holds 02:27:30, whose stretch ended on the over -> under cross at
                 02:30:00 - so the counterside joins on the same cross as the sameside
    the lists    sameside the row's own trade's captures, counterside the opposing trade's (the page's flip set) - the
                 last 3 joined at the row, printed oldest first
    the values   the cell's own line r, 0 dp, half up from the printed 1 dp (his 1129 *"Printed 1-dp values"*)

Then *"navy is too dark. try a sky blue color"* and *"swap the lines: sameside will be the bottom line, counter on the top
line"* (page script). BANKED 2026-12-02 with the oracle pair; every knob of this module: docs/fdm3/1202_oracle_pair.md
section 7.

MINE (structural): a printed ws1r of exactly 50.0, or none, keeps the last side (his 1129 *"Keep the last side"* on the
extremum's 50); the tape's first row is no entry (there is no row before it); fewer than 3 captures joined, or no r on the
row holding one: '-' in that slot; on htf-oracle a capture joins on the first row whose print bar is at or after the print
bar of oracle's cross row; the byte layout (6 per line - the 3 sameside then the 3 counterside values - 255 = none).
"""
import numpy as np

NONE10 = -32768          # the printed r line's own "no value" (x 10 int16)
VAL_NONE = 255
P50 = 500                # 50.0 x 10
NEVER = np.iinfo(np.int64).max
SLOTS = 3


def r_side(r10):
    """Per oracle row, the side of 50 the printed ws1r is on. -> int64: +1 over 50.0, -1 under; exactly 50.0 or no value
    keeps the last side; 0 before the first row with a side."""
    v = np.asarray(r10, np.int64)
    s = np.where(v == NONE10, 0, np.sign(v - P50))
    has = np.where(s != 0, np.arange(len(s)), -1)
    last = np.maximum.accumulate(has) if len(s) else has
    return np.where(last >= 0, s[np.maximum(last, 0)], 0).astype(np.int64)


def captures(aw, side):
    """aw: per oracle row, the ws1 cell prints AW(exf) on one trade. side: r_side(). -> the oracle rows captured, ascending:
    per stretch of side, the last entry into AW(exf)."""
    aw = np.asarray(aw, bool)
    side = np.asarray(side, np.int64)
    assert len(aw) == len(side), (len(aw), len(side))
    ent = np.flatnonzero(aw & np.concatenate([[False], ~aw[:-1]]))
    if not len(ent):
        return ent.astype(np.int64)
    st = np.concatenate([[0], np.cumsum(side[1:] != side[:-1])])[ent]
    return ent[np.concatenate([st[1:] != st[:-1], [True]])].astype(np.int64)


def joins(cap, side, trade):
    """-> per capture, the oracle row it joins the lists on, for a row on trade `trade`: -1 SHORT, the first row after it
    where ws1r has crossed from over 50 to under 50; +1 LONG, under to over. NEVER when no such cross follows."""
    side = np.asarray(side, np.int64)
    assert trade in (-1, 1), trade
    x = np.flatnonzero((side[1:] == trade) & (side[:-1] == -trade)) + 1
    k = np.searchsorted(x, cap, side='right')
    j = np.where(k < len(x), x[np.minimum(k, max(len(x) - 1, 0))] if len(x) else NEVER, NEVER).astype(np.int64)
    assert (j > cap).all(), 'a capture joins on or before its own row'
    return j


def slots(join_bar, prt):
    """join_bar: per capture (ascending), the 5 s bar it joins on - NEVER none. prt: each page row's print bar.
    -> int64 (rows, SLOTS): per row the indices of the last SLOTS captures joined at its print bar, oldest first, -1 none."""
    jb = np.asarray(join_bar, np.int64)
    assert (np.diff(jb) >= 0).all(), 'a later capture joins before an earlier one'
    n = np.searchsorted(jb, np.asarray(prt, np.int64), side='right')        # captures joined at each row
    out = np.stack([n - SLOTS + q for q in range(SLOTS)], 1)
    return np.where(out >= 0, out, -1).astype(np.int64)


def holding_row(bar, first, row_bars):
    """-> per 5 s bar, the page row whose slot holds it (his "The row holding it")."""
    first = np.asarray(first, np.int64)
    h = np.searchsorted(first, np.asarray(bar, np.int64), side='right') - 1
    assert (h >= 0).all() and (np.asarray(bar) - first[h] < int(row_bars)).all(), 'a bar in no row slot'
    return h.astype(np.int64)


def values(ix, cap_row, r10):
    """ix: slots() for one list; cap_row: per capture, the page row holding it; r10: one line's printed r per page row,
    x 10. -> uint8 (rows, SLOTS): the r at 0 dp, half up, VAL_NONE for no capture or no r."""
    r10 = np.asarray(r10, np.int64)
    ok = ix >= 0
    v = np.full(ix.shape, NONE10, np.int64)
    v[ok] = r10[np.asarray(cap_row, np.int64)[ix[ok]]]
    good = v != NONE10
    assert ((v[good] >= 0) & (v[good] <= 1000)).all(), 'an r outside 0..100'
    out = np.full(ix.shape, VAL_NONE, np.uint8)
    out[good] = ((v[good] + 5) // 10).astype(np.uint8)
    return out


def text(vals):
    """the line one cell prints, as the page's JS writes it: three values, '-' for none, joined by '|'."""
    return '|'.join('-' if int(x) == VAL_NONE else '%d' % int(x) for x in vals)

"""fdm3-oracle's DIV / PM line on ws1..ws6 - HIS 1126.

HIS WORDS: *"for ws1-6r, test for divergence using anchor-floater"* / *"add a row between up|dn and AW/TO for the
output. the output will print DIV or PM (or blank)"* / *"the setting of the anchor triggers the mech to test for
divergence and pricematch"* / *"the floater is set by the mech.  the  r line must have passed 50 and come back to the
testing side to qualify as a floater - this is the mech's default"* / *"the anchor should be set on the target-side. ie
for a short, the anchor triggers on low-side. inverse for long"*.

THE ANCHOR, HIS 1126 (replacing gcws45Mage): *"drop g45Mage as the anchor. its replacement is dynamic: at ws1b crossing
to ib on closed-prev, lookback for the same side ws1r extrema (capped at ws1b crossing to oob),  and make that the
anchor. strictly causal - the output will be printed on the ws1b to ib event"*.

HIS ANSWERS 1126:
    the series    *"Emerging"* - the r values the read compares, every 5 s bar (ws1b's cross is closed-prev, his words)
    the trades    *"The anchor's own test"*: the SHORT trade (target-side LOW) shows the LOW-side events, each a bullish
                  test; the LONG trade (target-side HIGH) the HIGH-side events, each a bearish test
    per TF        *"ws1r's bar for all six"* - one anchor bar per event, ws1r..ws6r each tested from it
    the cap       *"That minute's open"* - the lookback starts at the open of the 1-minute bar that closed oob

THE RULE:
    the event     closed-prev ws1b (each 1-minute bar's :55 value, read from the next minute's :00 bar) crosses from
                  oob to ib at the 15/85 fences: jig.oob_dwell_ib_cross at 1 bar, which also hands back the oob run
    the window    from the open of the 1-minute bar whose close put closed-prev ws1b in that oob, to the event bar
    the anchor    ws1r's extremum in the window on the event's side - its low after the LOW oob, its high after the
                  HIGH oob; a tie keeps the EARLIEST bar (MINE, jig.anchor_floater's own tie rule)
    the test      jig.anchor_floater(ws{TF}r, close, dr, anchor) - THE divergence read - at its own defaults: the pivot
                  is r's last run past 50 holding 12 bars and reaching 2 points past, the floater the r extreme back on
                  the testing side before it, 5-minute blocks, stopping after 2 blocks with no new extreme. dr -1 after
                  the LOW oob (the anchor is a low, the bullish test), +1 after the HIGH oob
    the output    state equal to dr DIV; |state| 2 PM; 0 or no floater blank. Printed on the row holding the EVENT bar
    r             the page's own ws1r..ws6r (fdm3 knob ORACLE_R_CFG, K 6 / RSI 6 / stoch 9), handed in by the caller
    price         the 5 s close, as every earlier anchor_floater caller

CAUSAL, asserted: the window ends at the event bar, the event is known at that bar, and anchor_floater reads only bars
at or before the anchor.

THE SECOND TRIGGER, HIS 1126: *"add a second trigger: ws1 flipping to AW.  this trigger will create the anchor on the AW
flip timestamp"*, his answers *"The page's flip row"* and *"DIV beats PM"*:
    the trigger   ws1's towards/away reads AW on a row and TO on the row before - the page's own white-AW flip (HIS 1110,
                  the cross code's +4), each trade on its own towards/away run
    the anchor    that row's read bar, the bar the page reads the AW at; ws1r..ws6r each tested from it
    the test      the row's target-side: the SHORT trade the bullish test (dr -1), the LONG trade the bearish (dr +1) -
                  MINE, his ws1b target-side rule carried over
    the row       the flip row itself
    both on a row DIV if either trigger's test is a divergence, else PM if either is a price match, else blank

DROPPED 1126: gcws45Mage as the anchor, and with it the knob `fdm3-div-g45-min-dwell`.
"""
import os
import sys

import numpy as np

V4 = '/home/joe/thecodes/docs/octo-freedom/1022_v4'
for _p in ('/home/joe/thecodes', V4, os.path.dirname(os.path.abspath(__file__))):
    if _p not in sys.path:
        sys.path.insert(0, _p)

TFS = (1, 2, 3, 4, 5, 6)         # HIS 1126 *"for ws1-6r"*
EVENT_LINE = 'ws1b'              # HIS 1126 *"at ws1b crossing to ib on closed-prev"*
EVENT_TF_S = 60                  # ws1b's own bar, the closed-prev read
ANCHOR_TF = 1                    # HIS 1126 *"lookback for the same side ws1r extrema"*, his answer *"ws1r's bar for all six"*
BLANK, DIV, PM = 0, 1, 2         # the byte the page prints: blank, DIV, PM


def _jig():
    from optimus9.analysis import jig as J
    return J


def anchors(r1):
    """Every event on the tape. -> [(event bar, side, anchor bar, window start bar)].
    `r1` the page's emerging ws1r. side -1 closed-prev ws1b left the LOW oob, +1 the HIGH."""
    import ln
    import v4_knobs as K
    import v4_closed_prev as CP
    ts = np.asarray(ln.ts, np.int64)
    cp = np.asarray(CP.series(np.asarray(ln.line(EVENT_LINE), float), EVENT_TF_S), float)
    r1 = np.asarray(r1, float)
    out = []
    for k, sd, d in _jig().oob_dwell_ib_cross(cp, K.OOB_HI, K.OOB_LO, 1):
        s = k - d                                          # the first bar closed-prev ws1b reads this oob
        b = int(s - 1)                                     # the :55 bar that closed oob - the value cp shows at s
        mo = int(np.searchsorted(ts, (ts[b] // (EVENT_TF_S * 1000)) * (EVENT_TF_S * 1000), side='left'))
        assert mo <= b < s <= k, ('the window is out of order', mo, b, s, k)
        w = r1[mo:k + 1]
        if not np.isfinite(w).any():
            continue
        a = mo + int(np.nanargmin(w) if sd < 0 else np.nanargmax(w))   # the first bar of a tie
        assert mo <= a <= k, 'the anchor is outside its window'
        out.append((int(k), int(sd), int(a), int(mo)))
    return out


def tests(r, close, anc=None):
    """The divergence read at every anchor, per TF. -> (events, {tf: [result dict or None per event]}).
    `r` {tf: the page's emerging ws{tf}r}; `close` the 5 s close."""
    J = _jig()
    anc = anchors(r[ANCHOR_TF]) if anc is None else anc
    px = np.asarray(close, float)
    out = {}
    for tf in TFS:
        rl = np.asarray(r[tf], float)
        out[tf] = [J.anchor_floater(rl, px, sd, a) for _k, sd, a, _mo in anc]
        assert all(x is None or x['anchor'][0] == a for x, (_k, _s, a, _m) in zip(out[tf], anc))
    return anc, out


def code(res, sd):
    """One test's byte: DIV, PM or BLANK. `sd` the event's side, which is the test's dr."""
    if res is None:
        return BLANK
    st = int(res['state'])
    if st == sd:
        return DIV
    if abs(st) == 2:
        return PM
    assert st == 0, ('a dr %+d test returned state %+d' % (sd, st))
    return BLANK


def rows(first, rb, nrows, r, close):
    """The page's bytes. -> ({target side: {tf: int8 [nrows]}}, events, tests).
    HIS 1126 the target-side: -1 (the SHORT trade) shows the LOW-side events, each a bullish test; +1 (the LONG trade)
    the HIGH-side events, each a bearish test. Each prints on the row whose 30 s slot holds its EVENT bar - his
    *"the output will be printed on the ws1b to ib event"* - `(event - first) // rb`, the cross row's own binning."""
    anc, res = tests(r, close)
    out = {-1: {}, 1: {}}
    for tgt, sd in ((-1, -1), (1, 1)):                 # HIS 1126 *"the anchor should be set on the target-side"*
        for tf in TFS:
            c = np.zeros(nrows, np.int8)
            seen = np.zeros(nrows, bool)
            for (k, s, _a, _mo), rs in zip(anc, res[tf]):
                if s != sd or k < first:
                    continue
                row = (k - first) // rb
                if row >= nrows:
                    continue
                assert not seen[row], ('two same-side events on one row', tf, row)
                seen[row] = True
                c[row] = code(rs, sd)
            out[tgt][tf] = c
    return out, anc, res


def aw_rows(st1, prt, sp, r, close, to, aw):
    """HIS 1126 the second trigger on one trade's rows. -> ({tf: int8 [rows]}, flip rows, anchor bars, {tf: results}).
    `st1` ws1's towards/away state at each row's read bar (the page's ST[1][prt]); `prt` the read bars; `sp` each row's
    target-side; `to` / `aw` towards_away's own state codes. A flip row reads AW where the row before read TO - the page's
    own +4 rule - and its anchor is its read bar."""
    J = _jig()
    st1 = np.asarray(st1)
    fr = np.flatnonzero((st1[:-1] == to) & (st1[1:] == aw)) + 1
    fr = fr[np.asarray(sp)[fr] != 0]
    ab = np.asarray(prt, np.int64)[fr]
    dr = np.where(np.asarray(sp)[fr] < 0, -1, 1)
    px = np.asarray(close, float)
    out, res = {}, {}
    for tf in TFS:
        rl = np.asarray(r[tf], float)
        res[tf] = [J.anchor_floater(rl, px, int(d), int(a)) for a, d in zip(ab, dr)]
        c = np.zeros(len(st1), np.int8)
        c[fr] = [code(x, int(d)) for x, d in zip(res[tf], dr)]
        out[tf] = c
    return out, fr, ab, res


def combine(a, b):
    """HIS 1126 *"DIV beats PM"*: one byte per cell from the two triggers - DIV if either is DIV, else PM if either is
    PM, else blank."""
    a, b = np.asarray(a, np.int8), np.asarray(b, np.int8)
    return np.where((a == DIV) | (b == DIV), DIV, np.where((a == PM) | (b == PM), PM, BLANK)).astype(np.int8)

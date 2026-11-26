"""`sweep-pivots` - Joe 1024 named it. The swing scale for a sweep, with no pivot pct to set.

WHY IT EXISTS. Joe 1024: *"getting swings correctly dialed is the most load-bearing mech in a
sweep - if we can't rely on them then we produce false results"*, and then *"I'm going to hand it
back to you and find a way to dynamically set it. fixing a pct has never completley served us -
now I feel like we have a way to automate it"*.

HIS MECH, verbatim across two messages:

    *"I'd be looking more at Mages crossing to ib across various TFs, maybe (ws3Mage, ws5Mage,
    ws10Mage, ws15, ws20, ws30). we can reliably predict that a mage crossing from oob to ib will
    always land on the MFE side."*

    *"given that a sweep allows full lookahead, you can collect the swings and pivots from all of
    the noted Mages. when you have an event to test, see how many per-Mage-pivots are closest to
    the event. if you have multiple TF's Mages pivots that align with the event, then your likely
    at a larger swing and can use the higher TFs swing to more accurately gauge the MFE (instead
    of using a small swings MFE)"*

HIS CLAIM, MEASURED AND SUPPORTED. Anchored on the PRIOR pivot - his correction, *"it should be
the prior pivot, if we're following my 'opens on the MFE side' view"* - 82% to 93% of Mage
oob->ib crosses open on the favourable side of the move's start, across every TF and every pivot
pct from 0.5 to 2.2. Measured FORWARD it had read 43% to 59%, because the next pivot is where the
move ENDS and that scored the cross against its own destination.

THE LADDER IS REAL, and it is why there is no pct here. Each Mage TF's own consecutive
opposite-side crosses bracket a leg, and the medians are monotone over the 94 days:

    ws1Mage 0.375%   ws2Mage 0.606%   ws3Mage 0.751%   ws5Mage 1.007%
    ws10Mage 1.477%  ws15Mage 1.831%  ws20Mage 2.198%  ws30Mage 2.633%

A single fixed pct can only ever match one rung - the equivalents run 0.3% to 1.5% - which is
what *"fixing a pct has never completley served us"* is, in numbers.

THE ONE KNOB, and it is a timing tolerance rather than a swing size. `ALIGN_S` 300 s, Joe 1024
*"agreed on 300s"*, from this measurement over 5,323 events:

    window   no marking TF     mean TFs marking
    60 s     3558 = 66.8%      0.46 of 8
    180 s     806 = 15.1%      1.97 of 8
    300 s     386 =  7.3%      2.42 of 8
    600 s      81 =  1.5%      3.08 of 8
    900 s      22 =  0.4%      3.47 of 8

TOLERANCE-FREE CONTAINMENT WAS MEASURED AND REJECTED. Asking instead whether the event falls
inside the leg a same-side cross opened needs no window at all, and ws30Mage then becomes the
highest marker on 2,350 of 5,323 events - 44.1% - because its legs run 14,157 s. The rung wins by
being wide, not by matching. Recorded here so nobody re-proposes it as the clean version.

LOOKAHEAD IS ALLOWED HERE AND ONLY HERE. Joe: *"given that a sweep allows full lookahead"*. A leg
is closed by a cross AFTER the event, so `scale` and `mfe` read the future on purpose. They are
SCORING, and no mech step may call them - `v4_test_script`'s stage guard asserts that separately.

THE FOUR-READ PIVOTS (HIS 1118) LIVE HERE WHOLE. HIS 1120: *"this isn't SRP.  the pivots can't belong in any fdm3
classes"* / *"sweep-pivots calls for a list of pivots, and the +15 button is there to import a different set of
pivots"*. Their rule (pooled_pivots), their pseudo trades (pooled_trades), their lookahead (pooled_final), the sets a
page imports (pivot_set: every pivot +15 min, every side flipped), their knobs (POOL_*, SET_SHIFT_MIN) and the pine
view of them (`python3 v4_sweep_pivots.py pine D0 D1 [out]`) are all in this file; v4_sweep_pivots.md section 10 is
their spec. A page or an fdm3 mech imports a set and picks which - it owns none of this.

THE 1125 REPAIR, AND THE RULES MOVED TO THE JIG. HIS 1125: *"I've found a flaw in sweep-pivots"* / *"there aree cases when
ws{TF}Mage prints oob after the actual pxs pivot, resulting in a pivot that is not the extremum"*, *"this isn't a new
mode, it's a repair of the existing ib to ib mech"* (*"four read pivots"*), *"make the repaired mode the default for
sweep pivots.  ensure everything is in the jig so that we are consistent in our behaviour"*, and on what moves
*"Everything"*. The rule is `optimus9.analysis.jig.sweep_pivots` (found when the closed ws{TF}Mage enters the opposite
oob, the last four-read cross to ib, walkback-to-lookforward, the 3-pivot scan); this file only FEEDS it the tape and
keeps the views: every pivot, leg, pseudo trade, set and swing scale below is built on the repaired pivots, at their
EXTREMUM bars (his 1125 *"The extremum bar"*). The 1024 overlapping legs and the 1118 last-cross legs are kept only as
explicit `legs(mode=...)` for comparisons - SUNSET, no default reads them.
"""
import os

import numpy as np

import ln
import v4_knobs as K
from optimus9.analysis import jig as JIG
from optimus9.analysis.jig import oob_ib_cross

# ── his TF list, and the two lines that are MINE ────────────────────────────────────────────────
TFS_HIS = ('ws3Mage', 'ws5Mage', 'ws10Mage', 'ws15Mage', 'ws20Mage', 'ws30Mage')
TFS_WIDE = ('ws1Mage', 'ws2Mage') + TFS_HIS
#   His 1024 list is the six. ws1Mage and ws2Mage are my addition and they are NOT a detail: at
#   ALIGN_S 300 they are the highest marking TF on 13.1% and 27.9% of events, 41.0% together. The
#   default is HIS six; `wide=True` is the variant, reported beside it and never as the baseline.

# ── THE KNOBS LIVE IN v4_knobs, NOT HERE. Joe 1024: *"if there's knobs, make sure they're
#    visible"*. v4_knobs is the one home, it refuses an off-ruled run, and `v4_sweep_pivots.knobs()`
#    prints them so any driver can log the set it ran under. Every `why` below is the MEASUREMENT
#    that set the value, not a preference.
PICK = K.SP_PICK          # 'lowest_pct' - his 1024 rule: the highest TF printing the lowest pct
BAND = K.SP_BAND          # 0.0 pct points - 53.6% of 37,178 pct gaps are EXACTLY 0, p50 = 0.0000
CONTAIN = bool(K.SP_CONTAIN)   # 0 - ON drops 2,198 of 5,323 events and triples the pivot distance
XWOB = K.SP_XWOB          # 18 bars = 90 s - his *"introduce a wob 18"*
ALIGN_S = K.SP_ALIGN_S    # 300 s - his *"agreed on 300s"*. UNREAD under PICK 'lowest_pct'
WIDE = K.SP_TFS == 'wide'  # the TF set. 'wide' = his six PLUS ws1Mage and ws2Mage - the set
#                            every banking measurement was run on. HIS 1024 list was the six and
#                            the extra two were mine; HIS 1108 ruling *"bank the current config and
#                            make it the machine"* makes all eight his

# ── THE FOUR-READ PIVOTS' KNOBS LIVE HERE, beside their code. HIS 1120: *"this isn't SRP.  the pivots can't belong
#    in any fdm3 classes"*. They were ORAC_PIVOT_TF, ORAC_PIVOT_DWELL_S and ORACLE_SHIFT in fdm3_knobs, at the same
#    values, so nothing moved. v4_knobs is not touched, so they follow v4_lift_e's precedent: env W_SP_<NAME>, a ruled
#    registry, and an off-ruled import refuses unless W_SP_EXPERIMENT=1.
POOL_TF = int(os.environ.get('W_SP_POOL_TF', 1))                 # the TF the four reads run on, ws1
POOL_DWELL_S = int(os.environ.get('W_SP_POOL_DWELL_S', 0))       # seconds the longest read must hold oob
SET_SHIFT_MIN = int(os.environ.get('W_SP_SET_SHIFT_MIN', 15))    # minutes, the +15 set's offset
#   HIS 1125 *"if you can think of any sweep-pivot knobs, add them to the spec"*: the repair's walk-back, defaults the jig's
WALK_STEP = int(os.environ.get('W_SP_WALK_STEP', JIG.SP_WALK_STEP))   # TF-bars per walk-back jump
WALK_CONF = int(os.environ.get('W_SP_WALK_CONF', JIG.SP_WALK_CONF))   # TF-bars, the final confirmation
POOL_EXPERIMENT = os.environ.get('W_SP_EXPERIMENT', '0') == '1'
POOL_RULED = {
    'POOL_TF': (1, 'his 1118: the four reads run on ws1'),
    'POOL_DWELL_S': (0, 'his 1118 *"ok for the dwell"*, after his own lag test killed 180'),
    'SET_SHIFT_MIN': (15, 'his 1119 *"rebuild 8792 with a pivot +15 minute button , and drop pivot +30 button"*'),
    'WALK_STEP': (3, 'his 1124 *"the walkback will jump back in 3 TF-bars at a time"*, BANKED 1125 with the repair'),
    'WALK_CONF': (4, 'his 1124 *"with a final 4 TF-bar confirmation"*, BANKED 1125 with the repair'),
}


def pool_check():
    """THE RULED CHECK for the four-read pivots' knobs. Refuses an off-ruled import unless W_SP_EXPERIMENT=1.
    -> [(knob, live, ruled, ok)]."""
    lv = dict(POOL_TF=POOL_TF, POOL_DWELL_S=POOL_DWELL_S, SET_SHIFT_MIN=SET_SHIFT_MIN, WALK_STEP=WALK_STEP,
              WALK_CONF=WALK_CONF)
    rows = [(k, lv[k], POOL_RULED[k][0], lv[k] == POOL_RULED[k][0]) for k in POOL_RULED]
    off = [r for r in rows if not r[3]]
    if off and not POOL_EXPERIMENT:
        raise SystemExit('REFUSED - four-read pivot knobs off the bank: %s. Set W_SP_EXPERIMENT=1 to run them.'
                         % ', '.join('%s=%r (ruled %r)' % (k, v, rv) for k, v, rv, _ in off))
    return rows


POOL_KNOBS = pool_check()
assert POOL_RULED['POOL_DWELL_S'][0] == JIG.SP_DWELL_S, 'the ruled dwell and the jig\'s have drifted apart'
assert (POOL_RULED['WALK_STEP'][0], POOL_RULED['WALK_CONF'][0]) == (JIG.SP_WALK_STEP, JIG.SP_WALK_CONF), \
    'the ruled walk-back and the jig\'s have drifted apart'


def _tfs(wide=None):
    """The TF set. `None` means the BANKED set, K.SP_TFS - so a caller cannot run an unbanked
    set by leaving the argument out."""
    return TFS_WIDE if (WIDE if wide is None else wide) else TFS_HIS


def knobs():
    """-> the knob set this module is running under, as (name, value, why) rows.

    So a driver can print what it ran under instead of a reader having to trust a docstring.
    """
    return [('SP_PICK', PICK, 'the highest TF printing the lowest pct - his 1024 rule'),
            ('SP_BAND', BAND, 'the near-same band, pct points. 53.6% of gaps are exactly 0'),
            ('SP_CONTAIN', int(CONTAIN), 'off - ON drops 2198 of 5323 events'),
            ('SP_XWOB', XWOB, 'bars IB must hold for a Mage cross - his wob 18'),
            ('SP_ALIGN_S', ALIGN_S, 'seconds, read ONLY by the window arm'),
            ('SP_TFS', K.SP_TFS, 'wide = his six plus ws1Mage and ws2Mage - RULED 1108, *"bank '
                                 'the current config and make it the machine"*')] + \
        [(k, v, POOL_RULED[k][1]) for k, v, _rv, _ok in POOL_KNOBS]     # how a pivot is chosen from the index.
#   'lowest_pct' Joe 1024: *"start at the lowest TF and scan upwards. you should find a series of
#              TFs printing the near-same distance from their own pivot to the event. the TF
#              swing/pivot to pick should be the highest TF printing the lowest pct (between pivot
#              and event)"*. The criterion is the PRICE distance from each TF's OWN pivot to the
#              event, not the time distance. TFs that agree on a pivot bar print an IDENTICAL pct,
#              so the rule picks the highest TF of the agreeing group and needs NO tolerance - the
#              *"near-same"* group resolves itself.
#   'nearest'  Joe 1024: *"pre-build the pivot data for all of the in-use Mages, then pick the
#              pivot from the index based on same direction and closeness to the prior pivot"*.
#              Closeness RANKS, it does not gate, so every event gets a pivot and ALIGN_S is not
#              read at all. This is the default because *"they all need to be rated"*.
#   'window'   the earlier form: a TF marks the event only within ALIGN_S, then the HIGHEST marking
#              TF wins. Kept because it is what the 300 s agreement was made against, and because
#              it is the only form that uses the confluence count.

_CX = {}
_IDX = {}
_LEG = {}
_LEGMAP = {}


def index(wide=None, xwob=None):
    """THE PRE-BUILT PIVOT INDEX across every in-use Mage. -> (bars, sides, tfs), bar-sorted.

    Joe 1024: *"pre-build the pivot data for all of the in-use Mages, then pick the pivot from the
    index"*. One pass per TF, cached, so a 5,323-event scoring run does not rebuild anything.
    `tfs` holds the TF's position in the ladder, so a higher number is a higher timeframe.
    """
    tfs = _tfs(wide)
    key = (tuple(tfs), XWOB if xwob is None else xwob)
    if key not in _IDX:
        b, sd, ti = [], [], []
        for n, t in enumerate(tfs):
            for p in pivots(_tf_of(t), xwob=xwob):          # HIS 1125 "Everything": the repaired pivots' extrema
                b.append(int(p['ext'])); sd.append(int(p['side'])); ti.append(n)
        o = np.argsort(np.asarray(b, int), kind='stable')
        _IDX[key] = (np.asarray(b, int)[o], np.asarray(sd, int)[o], np.asarray(ti, int)[o], tfs)
    return _IDX[key]


def crosses(tf, xwob=None):
    """Every oob->ib cross of one Mage. -> list of (cross, confirm, side).

    `side` is the side of the oob run the line LEFT: +1 it was high, -1 it was low. `confirm` is
    cross + xwob - 1, the first bar the cross is knowable. Cached per (tf, xwob).
    """
    xwob = XWOB if xwob is None else xwob
    key = (tf, xwob)
    if key not in _CX:
        _CX[key] = oob_ib_cross(mage(tf), K.OOB_HI, K.OOB_LO, xwob)
    return _CX[key]


def mage(tf):
    """One Mage line by name. -> array. ws1Mage .. ws30Mage AND the sub-wsf names.

    HIS 1108 asked for *"TF1,2,3 and gcws30"*. `ln.line` parses ws{tf}{role} and multiplies the
    digits by 60, so `ln.line('gcws30Mage')` cannot resolve a 30 s line at all - it raises on the
    digit scan. v4_live_lines.sub_line is the resolver that reads the production LineStore spec, so
    a sub-wsf name comes back as the same array the live tree reads. One place decides which
    resolver a name needs, so no caller has to know.
    """
    tf = str(tf)
    if tf.startswith('ws') and tf[2].isdigit():
        return np.asarray(ln.line(tf), float)
    import v4_live_lines as _LL
    return np.asarray(_LL.sub_line(tf), float)


def _tf_of(tf):
    """'ws5Mage' / 5 -> 5. The repaired pivots run the four reads of ws{TF}, so a name must be ws{n}Mage."""
    if isinstance(tf, (int, np.integer)):
        return int(tf)
    s = str(tf)
    assert s.startswith('ws') and s.endswith('Mage') and s[2:-4].isdigit(), \
        'the repaired sweep pivots need ws{TF}Mage and ws{TF}b; %r has no four reads' % s
    return int(s[2:-4])


def pivots(tf=None, dwell_s=None, xwob=None, reads=('Mage', 'b')):
    """HIS 1125 THE REPAIRED FOUR-READ PIVOTS of ws{tf}, on the tape. -> jig.sweep_pivots' list (see its docstring).

    This is the tape FEED only: the four reads (ws{tf}Mage and ws{tf}b, each emerging and closed-prev), the closed
    ws{tf}Mage, the 5 s lows and highs. Every rule is the jig's. Cached per (tf, dwell, xwob, reads)."""
    tf = POOL_TF if tf is None else _tf_of(tf)
    dwell_s = POOL_DWELL_S if dwell_s is None else int(dwell_s)
    xwob = XWOB if xwob is None else xwob
    key = ('repaired', tf, int(dwell_s), xwob, tuple(reads))
    if key not in _LEG:
        import v4_closed_prev as CP
        import v4_backstop_trades as BT
        rd = []
        for role in reads:
            em = np.asarray(ln.line('ws%d%s' % (tf, role)), float)
            rd += [em, np.asarray(CP.series(em, tf * 60), float)]
        cx = JIG.pooled_crosses(rd, K.OOB_HI, K.OOB_LO, xwob)
        st, en = JIG.tf_bars(ln.ts, tf)
        _close, hi, lo = BT.prices()
        mg = np.asarray(ln.line('ws%dMage' % tf), float)[en]
        _LEG[key] = JIG.sweep_pivots(cx, mg, st, en, lo, hi, K.OOB_HI, K.OOB_LO, dwell_s=dwell_s,
                                     step=WALK_STEP, confirm=WALK_CONF)
    return _LEG[key]


def legs(tf, xwob=None, mode=None):
    """The legs one Mage brackets. -> list of (open, close, side).

    `mode` picks HOW, and the DEFAULT IS HIS 1125 REPAIR - *"make the repaired mode the default for sweep pivots"*,
    *"Everything"*:
      None / 'repaired' consecutive repaired pivots of ws{TF} (`pivots`): a leg opens on one pivot's EXTREMUM bar and
                       closes on the next one's. They tile and never overlap; `side` is the opening pivot's side.
      'banked'         SUNSET 2026-11-25 - the 1024 legs: every cross opens a leg and it closes on the FIRST opposite
                       cross; they overlap. Kept only so a comparison can print the old beside the new.
      'last_cross'     SUNSET 2026-11-25 as a default; still read by fdm3's ORAC_LEG_MODE knob. HIS 1118 fdm3 MODE, in his words: *"I thought sweep-pivots went from 'last
                       cross to ib' to opposing side 'last-cross to ib'"*. Each RUN of same-side
                       crosses collapses to its last, so the legs tile end to end and never
                       overlap. HIS 1118: *"don't rebuild it - create a mode for this new mech so
                       that the existing pivots remain untouched in any now or future fdm3-oracle
                       updates"*. On ws2Mage it yields 1564 legs, which is the pseudo trade count,
                       because towards_away's pivot builder already collapses same-side runs this
                       way.
    Both modes pair CONFIRM bars, not cross bars - the first bar a cross is knowable.

    A leg opens on a cross and closes on the next OPPOSITE-side cross of the same line. Both ends
    are mechanism-defined, which is the whole point - no pct and no horizon. `side` is the opening
    cross's side, so a leg opened by a LOW cross is a leg the price rises through.

    EVERY cross opens a leg. The first version paired only ADJACENT crosses and skipped any cross
    followed by another on the same side, so those crosses had no leg at all and `scale` reported
    them as unmarked. On the 18-event check that silently dropped 7 events whose marking cross was
    90 to 410 s away - inside ALIGN_S - and printed them as "none marks it". Consecutive same-side
    crosses are a line re-entering oob and leaving again; each of them still opens a leg that runs
    to the next opposite boundary, so the legs OVERLAP and that is correct.
    """
    xwob = XWOB if xwob is None else xwob
    mode = 'repaired' if mode is None else mode
    assert mode in ('repaired', 'banked', 'last_cross'), mode
    key = (tf, xwob, mode)
    if key in _LEG:
        return _LEG[key]
    if mode == 'repaired':
        pv = pivots(_tf_of(tf), xwob=xwob)
        _out = [(int(pv[i]['ext']), int(pv[i + 1]['ext']), int(pv[i]['side'])) for i in range(len(pv) - 1)]
        assert all(_out[i][1] == _out[i + 1][0] for i in range(len(_out) - 1)), 'the repaired legs must tile'
        _LEG[key] = _out
        return _out
    if mode == 'last_cross':
        #   HIS 1118 MODE: keep only the LAST cross of each same-side run, then consecutive pairs
        #   are the legs. They tile - one leg's close is the next one's open - and never overlap.
        _xc = crosses(tf, xwob)
        _last = [_xc[i] for i in range(len(_xc))
                 if i + 1 == len(_xc) or int(_xc[i + 1][2]) != int(_xc[i][2])]
        _out = [(int(_last[i][1]), int(_last[i + 1][1]), int(_last[i][2]))
                for i in range(len(_last) - 1)]
        assert all(_out[i][1] == _out[i + 1][0] for i in range(len(_out) - 1)), \
            'his last_cross legs must tile, one leg closing where the next opens'
        assert all(_out[i][2] != _out[i + 1][2] for i in range(len(_out) - 1)), \
            'two of his last_cross legs in a row share a side'
        _LEG[key] = _out
        return _out
    xc = crosses(tf, xwob)
    out, nxt = [], {}
    for i in range(len(xc) - 1, -1, -1):              # one backward pass, not a nested scan
        s0 = int(xc[i][2])
        o = nxt.get(-s0)
        if o is not None:
            out.append((int(xc[i][1]), o, s0))
        nxt[s0] = int(xc[i][1])
    out.sort()
    _LEG[key] = out
    return out


def pooled_pivots(tf=None, dwell_s=None, xwob=None, reads=('Mage', 'b')):
    """HIS 1118 FOUR-READ PIVOTS, REPAIRED HIS 1125. -> list of (extremum bar, cross bar, side), alternating.

    The rule is the jig's (jig.sweep_pivots, fed by `pivots`). Until 2026-11-25 the pivot was the four reads' FINAL
    cross to ib - HIS 1118 *"we're going from a 'final' cross to ib, to the next 'final' cross to ib"* - and its first
    element was that cross's confirm bar. HIS 1125 found the flaw (the final cross is not always at the extremum) and
    ruled the repair; the first element is now the pivot's EXTREMUM bar, after every modification. The four reads, the
    dwell (POOL_DWELL_S 0) and the 90 s confirm (SP_XWOB 18) are unchanged. At the bank, POOL_TF 1, this is ws1."""
    return [(int(p['ext']), int(p['cross']), int(p['side'])) for p in pivots(tf, dwell_s, xwob, reads)]


def pooled_final(tf=None, dwell_s=None, xwob=None, reads=('Mage', 'b')):
    """THE REPAIRED PIVOTS' LOOKAHEAD, as bars. -> {pivot's extremum bar: the bar it is first FOUND}.

    HIS 1125 *"the entry to an opposing oob validates the final ib"* and his answer *"ws{TF}Mage enters opposite oob"*:
    a pivot is found at the 5 s bar after the closed ws{TF}Mage first closes in the opposite oob. Its extremum can move
    after that (the 3-pivot re-check); each pivot's `hist` in `pivots` has every bar it moved on."""
    return {int(p['ext']): int(p['found']) for p in pivots(tf, dwell_s, xwob, reads)}


def pooled_trades(tf=None, dwell_s=None, xwob=None, reads=('Mage', 'b')):
    """The pseudo trades the repaired four-read pivots make. -> [(open bar, close bar, target-side)].

    ONE HOME for a construction that was written inline in the fdm3-oracle page and recomputed, as
    a DIFFERENT producer, in the fdm3 probe. Joe 1119 caught that: *"we shouldn't be using ws2Mage.
    a new mode was build in sweep-pivots that relies on ws1 to ib, to the opposing oob to ib - this
    is the mode that 8792 is using"*.

    HIS 1125 *"The extremum bar"*: a trade OPENS on a pivot's extremum bar and closes on the next pivot's. Its
    TARGET-SIDE IS MINUS THE PIVOT'S SIDE: a HIGH pivot opens a trade heading low.
    LOOKAHEAD: the extremum is not when the pivot is known - pooled_final is. Inside a trade a reader can be causal;
    the trade itself is not - his 1109 *"noted - it's not a realtime tool"*.
    """
    pv = pooled_pivots(tf, dwell_s, xwob=xwob, reads=reads)
    out = []
    for i, (e, _c, sd) in enumerate(pv):
        cl = pv[i + 1][0] if i + 1 < len(pv) else ln.N
        if e < ln.N:
            out.append((int(e), int(min(cl, ln.N)), -int(sd)))
    assert all(out[k][2] != out[k + 1][2] for k in range(len(out) - 1)), \
        'two pooled trades in a row share a target-side'
    assert all(out[k][0] < out[k][1] for k in range(len(out))), 'a pooled trade closes before it opens'
    return out


def pivot_set(trades, shift_min=0, flip=False):
    """ANOTHER SET OF PIVOTS for a page to import - HIS 1120 *"the +15 button is there to import a different set of
    pivots"*, and the flip button *"same treatment"*. -> [(open bar, close bar, target-side)].

      shift_min  every pivot that many minutes later (HIS 1112 / 1119, SET_SHIFT_MIN 15): each pseudo trade's open and
                 close move by the same amount; a trade that would open past the tape is dropped and the last one
                 still closes at the tape's end
      flip       every pivot's side flipped on its own bar (HIS 1113 *"flips the pivots directions"*): the same bars,
                 the other target-side
    `trades` is any pivot-trade list - pooled_trades, or towards_away.pseudo_trades's ws2Mage one.
    """
    k = int(shift_min) * 12                          # 5 s bars
    return [(o + k, min(c + k, ln.N), -s if flip else s) for o, c, s in trades if o + k < ln.N]


def carried_set(trades, shift_min=0, flip=False):
    """HIS 1121 *"B"*, the fdm3-oracle +15 button as he picked it. The option as I put it to him, on the 2026-09-14
    22:18:25 down trade: it keeps its 22:18:25 open and its hunt, only the close moves (to 22:52:25), the rows before
    22:36:30 stay as found, 22:37:00 to 22:51:30 continue the same trade, and each next trade's first 15 min show the
    previous trade carried on. -> [(open, show, close, target-side)].

      open   the trade's own open - its towards/away run and hunt start there
      show   open + shift_min, the first bar it prints on
      close  its close + shift_min, the tape's end at most
    The print windows [show, close) are exactly pivot_set's trades, so the target-side on every row is unchanged;
    only the run under them starts at the trade's own open. `flip` as pivot_set.
    """
    k = int(shift_min) * 12                          # 5 s bars
    out = [(o, o + k, min(c + k, ln.N), -s if flip else s) for o, c, s in trades if o + k < ln.N]
    assert [(sh, c, s) for o, sh, c, s in out] == pivot_set(trades, shift_min, flip), 'carried windows are not pivot_set\'s'
    return out


def marks(tf, bar, side, align_s=None, xwob=None):
    """Does this Mage mark `bar` on `side`. -> the extremum bar of its nearest same-side repaired pivot, or None.

    *"see how many per-Mage-pivots are closest to the event"*. Nearest in EITHER direction: a
    cross before the event is the move's own start and a cross after it is the same boundary seen
    late, so excluding one side would answer a different question.
    """
    align_s = ALIGN_S if align_s is None else align_s
    c = np.array([q['ext'] for q in pivots(_tf_of(tf), xwob=xwob) if q['side'] == side])   # HIS 1125 the repaired pivots
    if not len(c):
        return None
    i = int(np.argmin(np.abs(c - bar)))
    return int(c[i]) if abs(int(c[i]) - bar) * 5 <= align_s else None


def scale(bar, side, wide=None, align_s=None, xwob=None):
    """The swing scale for one event. -> dict or None.

    *"if you have multiple TF's Mages pivots that align with the event, then your likely at a
    larger swing and can use the higher TFs swing"* - so the HIGHEST marking TF wins, and the leg
    it returns is that TF's own.

    -> {'tf', 'n_marking', 'marking', 'cross', 'open', 'close', 'leg_pct'} or None when no TF
    marks the event inside `align_s`. None is reported, never substituted: 386 of 5,323 events are
    unscorable at 300 s and that is 7.3% of the population, not a rounding error.
    """
    tfs = _tfs(wide)
    if PICK == 'nearest':
        b, sd, ti, names = index(wide, xwob)
        m = sd == side
        if not m.any():
            return None
        bb, tt = b[m], ti[m]
        d = np.abs(bb - bar)
        best = int(d.min())
        cand = np.flatnonzero(d == best)                 # ties: the HIGHEST TF, his confluence rule
        j = int(cand[int(np.argmax(tt[cand]))])
        tf, cross = names[int(tt[j])], int(bb[j])
        hit = [(names[int(t)], int(x)) for x, t in zip(bb[d <= best], tt[d <= best])]
    else:
        hit = [(t, marks(t, bar, side, align_s, xwob)) for t in tfs]
        hit = [(t, c) for t, c in hit if c is not None]
        if not hit:
            return None
        tf, cross = hit[-1]                              # tfs is ordered low -> high
    for o, z, s in legs(tf, xwob):
        if o == cross:
            return {'tf': tf, 'n_marking': len(hit), 'marking': [t for t, _ in hit],
                    'cross': cross, 'open': o, 'close': z, 'leg_pct': None}
    return {'tf': tf, 'n_marking': len(hit), 'marking': [t for t, _ in hit],
            'cross': cross, 'open': cross, 'close': None, 'leg_pct': None}


def per_tf(bar, side, close_px, wide=None, xwob=None):
    """Each in-use Mage's own pivot for this event, and the pct from it. -> list, lowest TF first.

    Per TF: its same-side repaired pivot nearest the event opens a leg (HIS 1125 - the field is still called 'cross'
    and now holds that pivot's extremum bar); that leg's extremum close on `side` is the TF's pivot; `pct` is the favourable-signed move from the pivot to the event. A TF appears
    only if its cross opens a closed leg, and - under CONTAIN - only if the EVENT falls inside it.
    """
    tfs = _tfs(wide)
    out = []
    for n, t in enumerate(tfs):
        c = np.array([q['ext'] for q in pivots(_tf_of(t), xwob=xwob) if q['side'] == side])   # HIS 1125 repaired
        if not len(c):
            continue
        cross = int(c[int(np.argmin(np.abs(c - bar)))])
        lg = legs(t, xwob)
        key = (t, XWOB if xwob is None else xwob)
        if key not in _LEGMAP:
            _LEGMAP[key] = {o: (o, z) for o, z, _ in lg}
        leg = _LEGMAP[key].get(cross)
        if leg is None:
            continue
        o, z = leg
        seg = np.asarray(close_px[o:z + 1], float)
        if not np.isfinite(seg).any():
            continue
        j = o + int(np.nanargmin(seg) if side < 0 else np.nanargmax(seg))
        p0 = float(close_px[j])
        if CONTAIN and not (o <= bar <= z):
            continue
        out.append({'tf': t, 'rung': n, 'cross': cross, 'open': o, 'close': z, 'pivot': j,
                    'pct': (float(close_px[bar]) - p0) / p0 * 100.0 * (-side),
                    'lag_s': (bar - j) * 5})
    return out


def swing(bar, side, close_px, wide=None, align_s=None, xwob=None):
    """The event's swing, measured inside the scale's own leg. -> dict or None.

        pivot      the leg's extremum on `side` - the LOW of a leg a LOW cross opened
        mfe_pct    the favourable excursion from the pivot to the leg's end
        given_pct  the favourable move already behind at the event bar
        share      given / mfe. How much of the swing the event gave away

    `close_px` is passed in rather than read here, so this module never loads a price series of
    its own and the one the caller scored with is the one used.
    """
    if PICK == 'lowest_pct':
        cands = per_tf(bar, side, close_px, wide, xwob)
        if not cands:
            return None
        lo = min(abs(c['pct']) for c in cands)
        tie = [c for c in cands if abs(c['pct']) <= lo + BAND]
        sc = max(tie, key=lambda c: c['rung'])          # the HIGHEST TF of the agreeing group
        sc = dict(sc, n_marking=len(tie), marking=[c['tf'] for c in tie], leg_pct=None)
    else:
        sc = scale(bar, side, wide, align_s, xwob)
    if sc is None or sc['close'] is None:
        return None
    o, z, fav = sc['open'], sc['close'], -side
    seg = np.asarray(close_px[o:z + 1], float)
    if not np.isfinite(seg).any():
        return None
    j = o + int(np.nanargmin(seg) if side < 0 else np.nanargmax(seg))
    p0 = float(close_px[j])
    if fav > 0:                                      # a LOW-opened leg rises off its low
        mfe = (float(np.nanmax(seg)) - p0) / p0 * 100.0
    else:                                            # a HIGH-opened leg falls off its high
        mfe = (p0 - float(np.nanmin(seg))) / p0 * 100.0
    given = (float(close_px[bar]) - p0) / p0 * 100.0 * fav
    return dict(sc, pivot=j, mfe_pct=mfe, given_pct=given,
                share=(given / mfe) if mfe > 0 else None,
                lag_s=(bar - j) * 5)


def pine(d0, d1, out=None):
    """HIS 1118 PINE VIEW of the four-read pivots - *"create a pine module that I can load on a TF1 pane and see your
    view of the pivots"*, *"useing only the red and green bgcolors mech"*. Moved here from fdm3's oracle_rows (its
    `pine` mode) at his 1120 SRP ruling: a view of the pivots is the pivots' own. The jig's emit_bgcolor owns the
    format and it is LOCKED - this only hands it two streams. -> (lows, highs, timestamps written)."""
    from optimus9.analysis import jig as JIG
    out = out or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'sweep_pivots_pooled.pine')
    pv = pooled_pivots()
    a, z = ln.K(d0 + ' 00:00:00'), ln.K(d1 + ' 23:59:55')
    TS = np.asarray(ln.ts, np.int64)
    #   A TF1 PANE'S BAR IS A MINUTE, so each pivot paints the minute bar holding it: its 5 s
    #   timestamp floored to the minute. The chart's `time` is that minute's open in ms.
    lo = sorted({int(TS[e] // 60000 * 60000) for e, c, sd in pv if a <= e <= z and sd < 0})     # HIS 1125 the extremum
    hi = sorted({int(TS[e] // 60000 * 60000) for e, c, sd in pv if a <= e <= z and sd > 0})
    #   HIS 1118 RULING on the sides: *" LOW target-side creates a *OUTGOING* LONG,..."*. So a
    #   LOW pivot opens a LONG and paints GREEN; a HIGH pivot opens a SHORT and paints RED.
    notes = [
        'sweep-pivots four-read pivots, %s .. %s' % (d0, d1),
        'HIS 1118 FOUR READS, REPAIRED HIS 1125: pool ws%dMage and ws%db, each EMERGING and' % (POOL_TF, POOL_TF),
        'CLOSED-PREV, into one list of oob->ib crosses. A pivot is FOUND when the closed',
        'ws%dMage closes in the opposite oob; the last cross to ib of the other side is the' % POOL_TF,
        'candidate, walkback-to-lookforward holds its extremum, and the 3-pivot scan moves it',
        'to the most extreme price since the previous opposite pivot. Painted on the EXTREMUM.',
        '',
        'GREEN = a LOW pivot, which opens an OUTGOING LONG - his " LOW target-side creates a',
        '        *OUTGOING* LONG,...". RED = a HIGH pivot, an OUTGOING SHORT.',
        '',
        'EACH PIVOT PAINTS THE MINUTE BAR THAT HOLDS IT, so load this on a 1 minute pane.',
        'The 5 s bar is floored to its minute. A cross is knowable %d s after it (the hold);' % (int(XWOB) * 5),
        'a pivot is knowable only from the bar it is found.',
        '',
        'the knobs: ' + ' '.join('%s=%s' % (k, v) for k, v, _rv, _ok in POOL_KNOBS if k.startswith('POOL')),
        'sweep-pivots: SP_XWOB=%d bars, oob %g/%g' % (int(XWOB), float(K.OOB_LO), float(K.OOB_HI)),
        'the tape: %d bars, %s .. %s' % (ln.N, ln.U(0), ln.U(ln.N - 1)),
        'pivots on the whole tape at this dwell: %d' % len(pv)]
    n = JIG._Score(None).emit_bgcolor(
        [{'name': 'pivot_high_short', 'ts': hi, 'color': 'color.red'},
         {'name': 'pivot_low_long', 'ts': lo, 'color': 'color.green'}],
        out, 'sweep-pivots pivots %s..%s' % (d0, d1), notes=notes)
    print('bars %d, %s .. %s' % (ln.N, ln.U(0), ln.U(ln.N - 1)))
    print()
    print('| the stream | colour | what it marks | pivots %s .. %s |' % (d0, d1))
    print('|' + '---|' * 4)
    print('| pivot_low_long | green | a LOW pivot, opening an OUTGOING LONG | %d |' % len(lo))
    print('| pivot_high_short | red | a HIGH pivot, opening an OUTGOING SHORT | %d |' % len(hi))
    print('| both | | | %d |' % (len(lo) + len(hi)))
    print()
    print('| the file | timestamps it carries |')
    print('|---|---|')
    print('| %s | %d |' % (out, n))
    return lo, hi, n


if __name__ == '__main__':
    import sys
    if len(sys.argv) >= 4 and sys.argv[1] == 'pine':
        pine(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) >= 5 else None)
    else:
        raise SystemExit('usage: python3 v4_sweep_pivots.py pine 2026-09-22 2026-09-28 [out.pine]')

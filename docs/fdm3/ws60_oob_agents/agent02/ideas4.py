"""agent02 ideas, sitting 4 (ledger 76-100), HIS 1129 rules: D.events 50-crossed (17 events per table), base at ws60r
level (h2.level_base), the seam jump (BRIEF READ FIRST item 4). run: python3 run4.py N [bank 'learned text'].
Every idea's yes_if is written in its block BEFORE it is run. Scoring: h2 docstring. Builders: h3, h4."""
import numpy as np

import h2
import h3
import h4
from h3 import combo, side_t, side_p, h2read_p
from h4 import L3, L5, STD2, xb, cascade, w60_follow_t, w60_follow_p, AND, armed_t, armed_p, yes, both_ge

IDEAS = {}


def idea(n):
    def w(f):
        IDEAS[n] = f
        return f
    return w


SEG = 'seg on every line (min / max inside the 50-segment, known at the row the line crosses back over / under 50); extremum row = the min / max row'
ARMED = ('armed: over77 armed = ws60r under 50 at some row since its last cross over 77; under23 armed = ws60r over 50 '
         'at some row since its last cross under 23 (the 50-crossed rule read forward, entry 47)')


# ---------------------------------------------------------------- 76
@idea(76)
def i76():
    return dict(idea='entry 32\'s x-axis read on the armed frame: entry 47 (ws3r + ws15r + ws30r, armed) kept when ws60r at the fire row is higher than ws60r at the row of ws30r\'s last trough (over77), lower than at the row of ws30r\'s last peak (under23)',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='on a row where one of the three gets a new known extremum: all three troughs AND over77 armed AND ws60r[row] > ws60r[ws30r last trough row] -> over77; all three peaks AND under23 armed AND ws60r[row] < ws60r[ws30r last peak row] -> under23; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= 0.93, events_predicted >= 15 AND stable median lead >= entry 47 (293 / 294 min) on both tables',
                make=combo(L3, None, AND(armed_t, w60_follow_t('ws30r')), AND(armed_p, w60_follow_p('ws30r'))),
                yes_fn=yes(lambda r, b: h3.both(r, lambda x: x['precision'] >= 0.93 and x['events_predicted'] >= 15)
                           and both_ge(r, 'stable_median_lead_min', 293, 294)))


# ---------------------------------------------------------------- 77
@idea(77)
def i77():
    return dict(idea='entry 76 plus the slow-first order: armed + ws60r follow at ws30r\'s extremum row, kept when ws30r\'s last extremum row is earlier than ws15r\'s (entry 75\'s read)',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='entry 76 condition AND ws30r last extremum row < ws15r last extremum row (both kinds); ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision > entry 75 (0.941 / 0.939) AND events_predicted >= 14 on both tables',
                make=combo(L3, None, AND(armed_t, w60_follow_t('ws30r'), xb('ws30r', 'ws15r')), AND(armed_p, w60_follow_p('ws30r'), xb('ws30r', 'ws15r'))),
                yes_fn=yes(lambda r, b: r['1min']['precision'] > 0.941 and r['3min']['precision'] > 0.939
                           and h3.both(r, lambda x: x['events_predicted'] >= 14)))


# ---------------------------------------------------------------- 78
@idea(78)
def i78():
    return dict(idea='entry 76 with the follow read taken at ws15r\'s extremum row: armed, kept when ws60r at the fire row is higher than ws60r at the row of ws15r\'s last trough (over77), lower than at ws15r\'s last peak row (under23)',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='on a row where one of the three gets a new known extremum: all three troughs AND over77 armed AND ws60r[row] > ws60r[ws15r last trough row] -> over77; all three peaks AND under23 armed AND ws60r[row] < ws60r[ws15r last peak row] -> under23; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision > entry 76 (0.912 / 0.922) AND events_predicted >= 16 on both tables',
                make=combo(L3, None, AND(armed_t, w60_follow_t('ws15r')), AND(armed_p, w60_follow_p('ws15r'))),
                yes_fn=yes(lambda r, b: r['1min']['precision'] > 0.912 and r['3min']['precision'] > 0.922
                           and h3.both(r, lambda x: x['events_predicted'] >= 16)))


# ---------------------------------------------------------------- 79
@idea(79)
def i79():
    return dict(idea='entry 76 with the follow read taken at ws3r\'s extremum row (the fastest line): armed, kept when ws60r at the fire row is higher than ws60r at the row of ws3r\'s last trough (over77), lower than at ws3r\'s last peak row (under23)',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='on a row where one of the three gets a new known extremum: all three troughs AND over77 armed AND ws60r[row] > ws60r[ws3r last trough row] -> over77; all three peaks AND under23 armed AND ws60r[row] < ws60r[ws3r last peak row] -> under23; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision > entry 78 (0.939 / 0.945) AND events_predicted >= 16 on both tables',
                make=combo(L3, None, AND(armed_t, w60_follow_t('ws3r')), AND(armed_p, w60_follow_p('ws3r'))),
                yes_fn=yes(lambda r, b: r['1min']['precision'] > 0.939 and r['3min']['precision'] > 0.945
                           and h3.both(r, lambda x: x['events_predicted'] >= 16)))


# ---------------------------------------------------------------- 80
@idea(80)
def i80():
    return dict(idea='ws15r alone on the armed frame with the follow read at its own extremum row: a new ws15r trough while over77 armed AND ws60r higher than at the trough\'s row -> over77; a new ws15r peak while under23 armed AND ws60r lower than at the peak\'s row -> under23',
                lines=['ws15r', 'ws60r'], extremum_rule='seg on ws15r (min / max inside the 50-segment, known at the cross back); extremum row = the min / max row',
                condition='at each ws15r known row: trough AND over77 armed AND ws60r[row] > ws60r[trough row] -> over77; peak AND under23 armed AND ws60r[row] < ws60r[peak row] -> under23; ' + ARMED,
                yes_if=STD2 + '; base = every ws15r extremum (same kind, at level); ALSO precision >= 0.90, events_predicted >= 16 AND stable median lead > entry 78 (235 / 213 min) on both tables',
                make=combo(['ws15r'], None, AND(armed_t, w60_follow_t('ws15r')), AND(armed_p, w60_follow_p('ws15r'))),
                yes_fn=yes(lambda r, b: h3.both(r, lambda x: x['precision'] >= 0.90 and x['events_predicted'] >= 16)
                           and r['1min']['stable_median_lead_min'] > 235 and r['3min']['stable_median_lead_min'] > 213))


# ---------------------------------------------------------------- 81
import ideas3  # noqa: E402


@idea(81)
def i81():
    return dict(idea='union of entry 78 (armed + follow at ws15r\'s row, 17 events) and entry 75 (armed + slow-first, the longer stable lead): every fire of either',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='entry 78 fires OR entry 75 fires (75: all three troughs AND over77 armed AND ws30r last trough row < ws15r last trough row -> over77; peaks mirrored)',
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= 0.93, events_predicted = 17 AND stable median lead > entry 78 (235 / 213 min) on both tables',
                make=h3.union(IDEAS[78]()['make'], ideas3.IDEAS[75]()['make']),
                yes_fn=yes(lambda r, b: h3.both(r, lambda x: x['precision'] >= 0.93 and x['events_predicted'] == 17)
                           and r['1min']['stable_median_lead_min'] > 235 and r['3min']['stable_median_lead_min'] > 213))


# ---------------------------------------------------------------- 82
SEAMJ = ('seamj: after the cross under 50 the trough is KNOWN at the end row of the first seam window of the line\'s own TF '
         'inside the segment whose direction is up (window = from the first row after the seam to the last row inside 10 min '
         'after it; direction = line at the last window row minus at the first); trough = the running min from the cross to that '
         'row; else known at the cross back over 50 (seg). peak mirrored; one per 50-segment')


@idea(82)
def i82():
    R = {'ws15r': ('seamj', None), 'ws30r': ('seamj', None)}
    return dict(idea='entry 78 with the seam jump (HIS 1129) on ws15r and ws30r: their troughs (peaks) known at their first post-jump window that turns up (down) inside the 50-segment, so the state turns earlier; the follow read at ws15r\'s extremum row guards it',
                lines=L3 + ['ws60r'], extremum_rule='ws15r, ws30r: ' + SEAMJ + '; ws3r: seg',
                condition='entry 78 condition (all three troughs AND over77 armed AND ws60r[row] > ws60r[ws15r last trough row] -> over77; peaks mirrored) on these extremum rules; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines on these rules (same kind, at level); ALSO precision >= 0.92, events_predicted >= 16 AND stable median lead > entry 78 (235 / 213 min) on both tables',
                make=combo(L3, R, AND(armed_t, w60_follow_t('ws15r')), AND(armed_p, w60_follow_p('ws15r'))),
                yes_fn=yes(lambda r, b: h3.both(r, lambda x: x['precision'] >= 0.92 and x['events_predicted'] >= 16)
                           and r['1min']['stable_median_lead_min'] > 235 and r['3min']['stable_median_lead_min'] > 213))


# ---------------------------------------------------------------- 83
@idea(83)
def i83():
    return dict(idea='the follow read at two rows: entry 78 (armed, ws60r higher than at ws15r\'s last trough row) AND entry 76 (ws60r higher than at ws30r\'s last trough row); peaks mirrored',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='on a row where one of the three gets a new known extremum: all three troughs AND over77 armed AND ws60r[row] > ws60r[ws15r last trough row] AND ws60r[row] > ws60r[ws30r last trough row] -> over77; peaks mirrored (lower than at both peak rows) -> under23; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision > entry 78 (0.939 / 0.945) AND events_predicted = 17 on both tables',
                make=combo(L3, None, AND(armed_t, w60_follow_t('ws15r'), w60_follow_t('ws30r')), AND(armed_p, w60_follow_p('ws15r'), w60_follow_p('ws30r'))),
                yes_fn=yes(lambda r, b: r['1min']['precision'] > 0.939 and r['3min']['precision'] > 0.945
                           and h3.both(r, lambda x: x['events_predicted'] == 17)))


# ---------------------------------------------------------------- 84
@idea(84)
def i84():
    return dict(idea='the slow-first gap in minutes (his note on positioning): entry 75 (armed + ws30r\'s last extremum row earlier than ws15r\'s) kept only when ws30r\'s extremum row is more than one ws30 bar (30 min) before ws15r\'s',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='on a row where one of the three gets a new known extremum: all three troughs AND over77 armed AND (ws15r last trough row - ws30r last trough row) > 30 min -> over77; peaks mirrored -> under23; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision > entry 75 (0.941 / 0.939) AND events_predicted >= 12 on both tables',
                make=combo(L3, None, AND(armed_t, xb('ws30r', 'ws15r', 30)), AND(armed_p, xb('ws30r', 'ws15r', 30))),
                yes_fn=yes(lambda r, b: r['1min']['precision'] > 0.941 and r['3min']['precision'] > 0.939
                           and h3.both(r, lambda x: x['events_predicted'] >= 12)))


# ---------------------------------------------------------------- 85
def deeper(a, b):
    """trough side: a's last trough lower than b's last trough; peak side: a's last peak higher than b's last peak."""
    def ft(d, S):
        return (S[a]['val'] < S[b]['val'])
    def fp(d, S):
        return (S[a]['val'] > S[b]['val'])
    return ft, fp


@idea(85)
def i85():
    ft, fp = deeper('ws15r', 'ws30r')
    return dict(idea='depth across lines (his cause: the depth of a line\'s last peak or trough) on entry 78: armed + follow at ws15r\'s row, kept when ws15r\'s last trough is lower than ws30r\'s last trough (over77) / ws15r\'s last peak higher than ws30r\'s (under23)',
                lines=L3 + ['ws60r'], extremum_rule=SEG + '; depth = the extremum value',
                condition='entry 78 condition AND ws15r last trough val < ws30r last trough val (over77) / ws15r last peak val > ws30r last peak val (under23); ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision > entry 78 (0.939 / 0.945) AND events_predicted >= 16 on both tables',
                make=combo(L3, None, AND(armed_t, w60_follow_t('ws15r'), ft), AND(armed_p, w60_follow_p('ws15r'), fp)),
                yes_fn=yes(lambda r, b: r['1min']['precision'] > 0.939 and r['3min']['precision'] > 0.945
                           and h3.both(r, lambda x: x['events_predicted'] >= 16)))


# ---------------------------------------------------------------- 86
def any_follow(lines, kinds=('trough', 'peak'), side=False):
    """fires on every new extremum of any line in `lines` (its own kind) when armed holds for that kind AND ws60r at the
    known row is past ws60r at the extremum's own row (higher for a trough, lower for a peak); side=True also needs
    ws60r < 50 (trough) / > 50 (peak). base = every new extremum of the lines (its own kind)."""
    def make(d):
        a77, a23 = h3.armed(d)
        w = d['ws60r']
        out, base = [], []
        for L in lines:
            for e in h2.extremums(d, L, 'seg'):
                T, X = e['ki'], e['xi']
                if e['kind'] == 'trough':
                    base.append((T, 'over77'))
                    if 'trough' in kinds and a77[T] and w[T] > w[X] and (not side or w[T] < 50):
                        out.append((T, 'over77'))
                else:
                    base.append((T, 'under23'))
                    if 'peak' in kinds and a23[T] and w[T] < w[X] and (not side or w[T] > 50):
                        out.append((T, 'under23'))
        return sorted(set(out)), base
    return make


@idea(86)
def i86():
    return dict(idea='each kind on its own rule: over77 from any single new trough of ws3r, ws15r or ws30r while over77 armed AND ws60r higher than at that trough\'s own row (no all-three state); under23 from entry 78 (all three peaks, armed, follow at ws15r\'s peak row)',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='over77: at a new trough of any of the three: over77 armed AND ws60r[row] > ws60r[trough row]; under23: all three last known extremums peaks AND under23 armed AND ws60r[row] < ws60r[ws15r last peak row], on a new extremum row; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= 0.92, events_predicted = 17 AND stable median lead > entry 81 (266 / 255 min) on both tables',
                make=h3.by_kind(any_follow(L3, ('trough',)), IDEAS[78]()['make'], 'over77'),
                yes_fn=yes(lambda r, b: h3.both(r, lambda x: x['precision'] >= 0.92 and x['events_predicted'] == 17)
                           and r['1min']['stable_median_lead_min'] > 266 and r['3min']['stable_median_lead_min'] > 255))


# ---------------------------------------------------------------- 87
def onset(tcomp, pcomp, lines, rules=None):
    """the composite read on every row: fires on each new known extremum row where it holds (as combo) AND on each row
    where it turns on (holds on this row, not on the row before). tcomp / pcomp take (d, S) and include the state."""
    rules = rules or {}

    def make(d):
        S = {L: h3.get_state(d, L, *rules.get(L, ('seg', None))) for L in lines}
        new = np.zeros(len(d['ws60r']), bool)
        for L in lines:
            new |= S[L]['new']
        tm = np.all([S[L]['kind'] == -1 for L in lines], axis=0) & tcomp(d, S)
        pm = np.all([S[L]['kind'] == 1 for L in lines], axis=0) & pcomp(d, S)
        on_t = tm & ~np.r_[False, tm[:-1]]; on_p = pm & ~np.r_[False, pm[:-1]]
        out = [(int(i), 'over77') for i in np.flatnonzero(tm & (new | on_t))]
        out += [(int(i), 'under23') for i in np.flatnonzero(pm & (new | on_p))]
        base = []
        for L in lines:
            base += h2.ext_preds(S[L]['ex'])
        return sorted(set(out)), base
    return make


@idea(87)
def i87():
    return dict(idea='entry 78 read on every row: the composite (all three troughs, over77 armed, ws60r higher than at ws15r\'s last trough row) also fires on the row it turns on between new extremums (the follow read or the armed read can turn on late); peaks mirrored',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='entry 78 condition, fired on every new known extremum row where it holds AND on every row where it turns on (holds there, not on the row before); ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= 0.93, events_predicted = 17 AND stable median lead > entry 78 (235 / 213 min) on both tables',
                make=onset(AND(armed_t, w60_follow_t('ws15r')), AND(armed_p, w60_follow_p('ws15r')), L3),
                yes_fn=yes(lambda r, b: h3.both(r, lambda x: x['precision'] >= 0.93 and x['events_predicted'] == 17)
                           and r['1min']['stable_median_lead_min'] > 235 and r['3min']['stable_median_lead_min'] > 213))


# ---------------------------------------------------------------- 88
@idea(88)
def i88():
    return dict(idea='entry 81 read on every row: union of entry 87 (78 on every row) and entry 75 read on every row (all three troughs, over77 armed, ws30r\'s last trough row earlier than ws15r\'s; fires where it holds on a new extremum row or turns on); peaks mirrored',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='entry 87 fires OR (entry 75 condition, fired on every new known extremum row where it holds AND on every row where it turns on); ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= 0.93, events_predicted = 17 AND stable median lead > entry 81 (266 / 255 min) on both tables',
                make=h3.union(IDEAS[87]()['make'], onset(AND(armed_t, xb('ws30r', 'ws15r')), AND(armed_p, xb('ws30r', 'ws15r')), L3)),
                yes_fn=yes(lambda r, b: h3.both(r, lambda x: x['precision'] >= 0.93 and x['events_predicted'] == 17)
                           and r['1min']['stable_median_lead_min'] > 266 and r['3min']['stable_median_lead_min'] > 255))


# ---------------------------------------------------------------- 89
@idea(89)
def i89():
    L = ['ws15r', 'ws30r']
    return dict(idea='entry 87 without ws3r: the ws15r + ws30r pair, armed, ws60r higher than at ws15r\'s last trough row (lower than at its last peak row), read on every row',
                lines=L + ['ws60r'], extremum_rule=SEG,
                condition='both troughs AND over77 armed AND ws60r[row] > ws60r[ws15r last trough row] -> over77; both peaks AND under23 armed AND ws60r[row] < ws60r[ws15r last peak row] -> under23; fired on every new known extremum row of the pair where it holds AND on every row where it turns on; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the two lines (same kind, at level); ALSO precision >= 0.93, events_predicted = 17 AND stable median lead > entry 87 (249 / 249 min) on both tables',
                make=onset(AND(armed_t, w60_follow_t('ws15r')), AND(armed_p, w60_follow_p('ws15r')), L),
                yes_fn=yes(lambda r, b: h3.both(r, lambda x: x['precision'] >= 0.93 and x['events_predicted'] == 17)
                           and r['1min']['stable_median_lead_min'] > 249 and r['3min']['stable_median_lead_min'] > 249))


# ---------------------------------------------------------------- 90
def follow_by(src, at):
    """line `src` at the row past its value at `at`'s last extremum row: higher for the trough side, lower for the peak side."""
    def ft(d, S):
        xi = S[at]['xi']; x = d[src]; ok = xi >= 0
        return ok & (x > x[np.where(ok, xi, 0)])
    def fp(d, S):
        xi = S[at]['xi']; x = d[src]; ok = xi >= 0
        return ok & (x < x[np.where(ok, xi, 0)])
    return ft, fp


@idea(90)
def i90():
    ft, fp = follow_by('ws30r', 'ws15r')
    return dict(idea='entry 87 with the follow read moved from ws60r to ws30r (lines only in the follow): armed, all three troughs, ws30r higher at the row than at ws15r\'s last trough row (lower than at its last peak row), read on every row',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='all three troughs AND over77 armed AND ws30r[row] > ws30r[ws15r last trough row] -> over77; all three peaks AND under23 armed AND ws30r[row] < ws30r[ws15r last peak row] -> under23; fired on every new known extremum row where it holds AND on every row where it turns on; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= entry 87 (0.942 / 0.948) AND events_predicted = 17 on both tables',
                make=onset(AND(armed_t, ft), AND(armed_p, fp), L3),
                yes_fn=yes(lambda r, b: r['1min']['precision'] >= 0.942 and r['3min']['precision'] >= 0.948
                           and h3.both(r, lambda x: x['events_predicted'] == 17)))


# ---------------------------------------------------------------- 91
def w60_vs_ago(minutes):
    def ft(d, S):
        r = minutes // h2.STEP_MIN[d['k']]; w = d['ws60r']
        prev = np.r_[np.full(r, np.nan), w[:-r]]
        return w > prev
    def fp(d, S):
        r = minutes // h2.STEP_MIN[d['k']]; w = d['ws60r']
        prev = np.r_[np.full(r, np.nan), w[:-r]]
        return w < prev
    return ft, fp


@idea(91)
def i91():
    ft, fp = w60_vs_ago(60)
    return dict(idea='control for entry 87: the ws60r follow read taken against ws60r one ws60 bar (60 min) before the row instead of at ws15r\'s last extremum row (tests whether ws15r\'s extremum row is load-bearing)',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='all three troughs AND over77 armed AND ws60r[row] > ws60r[row - 60 min] -> over77; all three peaks AND under23 armed AND ws60r[row] < ws60r[row - 60 min] -> under23; fired on every new known extremum row where it holds AND on every row where it turns on; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= entry 87 (0.942 / 0.948) AND events_predicted = 17 AND stable median lead >= 249 on both tables (yes = ws15r\'s row adds nothing over a fixed 60 min span)',
                make=onset(AND(armed_t, ft), AND(armed_p, fp), L3),
                yes_fn=yes(lambda r, b: r['1min']['precision'] >= 0.942 and r['3min']['precision'] >= 0.948
                           and h3.both(r, lambda x: x['events_predicted'] == 17) and both_ge(r, 'stable_median_lead_min', 249, 249)))


# ---------------------------------------------------------------- 92
@idea(92)
def i92():
    L = ['ws3r', 'ws15r']
    return dict(idea='entry 87 without ws30r: the ws3r + ws15r pair, armed, ws60r higher than at ws15r\'s last trough row (lower than at its last peak row), read on every row (the per-event trace of 88 shows the first fire is the stable fire on 15 of 17 events, so the lead waits on the slowest line\'s cross back over / under 50)',
                lines=L + ['ws60r'], extremum_rule=SEG,
                condition='both troughs AND over77 armed AND ws60r[row] > ws60r[ws15r last trough row] -> over77; both peaks AND under23 armed AND ws60r[row] < ws60r[ws15r last peak row] -> under23; fired on every new known extremum row of the pair where it holds AND on every row where it turns on; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the two lines (same kind, at level); ALSO precision >= 0.92, events_predicted = 17 AND stable median lead > entry 88 (273 / 273 min) on both tables',
                make=onset(AND(armed_t, w60_follow_t('ws15r')), AND(armed_p, w60_follow_p('ws15r')), L),
                yes_fn=yes(lambda r, b: h3.both(r, lambda x: x['precision'] >= 0.92 and x['events_predicted'] == 17)
                           and r['1min']['stable_median_lead_min'] > 273 and r['3min']['stable_median_lead_min'] > 273))


# ---------------------------------------------------------------- 93
@idea(93)
def i93():
    side_and = lambda f, s: AND(f, s)
    return dict(idea='entry 88 plus ws60r\'s side of 50: over77 fires only while ws60r is under 50, under23 only while ws60r is over 50 (tests whether the side read adds to armed + follow)',
                lines=L3 + ['ws60r'], extremum_rule=SEG,
                condition='entry 88 condition (87 OR 75, both read on every row) AND ws60r < 50 for over77 / ws60r > 50 for under23; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision > entry 88 (0.939 / 0.944), events_predicted = 17 AND stable median lead >= entry 88 (273 / 273 min) on both tables',
                make=h3.union(onset(AND(armed_t, w60_follow_t('ws15r'), side_t), AND(armed_p, w60_follow_p('ws15r'), side_p), L3),
                              onset(AND(armed_t, xb('ws30r', 'ws15r'), side_t), AND(armed_p, xb('ws30r', 'ws15r'), side_p), L3)),
                yes_fn=yes(lambda r, b: r['1min']['precision'] > 0.939 and r['3min']['precision'] > 0.944
                           and h3.both(r, lambda x: x['events_predicted'] == 17) and both_ge(r, 'stable_median_lead_min', 273, 273)))


# ---------------------------------------------------------------- 94
def w60dir(mode):
    def ft(d, S):
        return h3.seam_dir(d, 'ws60r', 60, mode)[0] > 0
    def fp(d, S):
        return h3.seam_dir(d, 'ws60r', 60, mode)[0] < 0
    return ft, fp


@idea(94)
def i94():
    ft, fp = w60dir('seam5')
    return dict(idea='HIS 1129 seam jump on the best armed frame: entry 87 with the follow read replaced by ws60r\'s own last post-seam direction (ws60r at hh:09 minus at hh:05 on the 1-minute table, hh:09 minus hh:06 on the 3-minute, after each 60-min seam): up for over77, down for under23',
                lines=L3 + ['ws60r'], extremum_rule=SEG + '; ws60r direction: known at hh:09, held to the next 60-min seam window',
                condition='all three troughs AND over77 armed AND ws60r last post-seam direction up -> over77; all three peaks AND under23 armed AND direction down -> under23; fired on every new known extremum row where it holds AND on every row where it turns on; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= entry 87 (0.942 / 0.948), events_predicted = 17 AND stable median lead >= entry 87 (249 / 249 min) on both tables',
                make=onset(AND(armed_t, ft), AND(armed_p, fp), L3),
                yes_fn=yes(lambda r, b: r['1min']['precision'] >= 0.942 and r['3min']['precision'] >= 0.948
                           and h3.both(r, lambda x: x['events_predicted'] == 17) and both_ge(r, 'stable_median_lead_min', 249, 249)))


# ---------------------------------------------------------------- 95
def w60_follow_lbx(line):
    """the follow read at the row of `line`'s 2 hour lookback extremum (h2 'lbx': at the row the line crosses back over
    / under 50, the min / max over the 2 hour lookback; that extremum's row), known at the cross back."""
    def mk(sign):
        def f(d, S):
            St = h3.get_state(d, line, 'lbx')
            xi = St['xi']; w = d['ws60r']; ok = xi >= 0
            # the lbx state's kind must match the side read (it drops repeats, so its last extremum can be older)
            want = -1 if sign > 0 else 1
            v = w[np.where(ok, xi, 0)]
            return ok & (St['kind'] == want) & ((w > v) if sign > 0 else (w < v))
        return f
    return mk(1), mk(-1)


@idea(95)
def i95():
    ft, fp = w60_follow_lbx('ws15r')
    return dict(idea='the brief\'s 2 hour lookback in the follow read: entry 87 with ws60r compared at the row of ws15r\'s actual extremum over the 2 hour lookback (the min / max of ws15r over the 2 h before its cross back over / under 50) instead of the min / max row inside the 50-segment',
                lines=L3 + ['ws60r'], extremum_rule=SEG + ' for the state; the follow row = ws15r\'s lbx extremum row (min / max over the 2 hour lookback at its cross back, known there; a repeat of the previous same-kind row is not new)',
                condition='all three troughs AND over77 armed AND ws15r\'s last lbx extremum a trough AND ws60r[row] > ws60r[its row] -> over77; peaks mirrored -> under23; fired on every new known extremum row where it holds AND on every row where it turns on; ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (seg, same kind, at level); ALSO precision >= entry 87 (0.942 / 0.948), events_predicted = 17 AND stable median lead >= entry 87 (249 / 249 min) on both tables',
                make=onset(AND(armed_t, ft), AND(armed_p, fp), L3),
                yes_fn=yes(lambda r, b: r['1min']['precision'] >= 0.942 and r['3min']['precision'] >= 0.948
                           and h3.both(r, lambda x: x['events_predicted'] == 17) and both_ge(r, 'stable_median_lead_min', 249, 249)))


# ---------------------------------------------------------------- 96
@idea(96)
def i96():
    L = L3
    under = combo(L, {'ws30r': (('seg', 'seamj'), None)}, side_t, AND(h2read_p, w60_follow_p('ws15r')))
    return dict(idea='entry 61 (the 2 h-read family) with the follow read on its under23 side: all three peaks AND ws60r > 50 AND ws60r over 77 in the 2 h lookback AND ws60r lower than at ws15r\'s last peak row (aimed at the one wrong episode of 61, the 09-28 under23 fires before the 09-29 08:00 over77); over77 as entry 61',
                lines=L + ['ws60r'], extremum_rule='ws30r troughs and peaks seamj (as entry 61), ws3r and ws15r seg; follow row = ws15r\'s last peak row (the max row inside the 50-segment)',
                condition='over77: a new trough of any of the three AND ws60r < 50 AND min(ws60r over 2 h) < 23; under23: all three last known extremums peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77 AND ws60r[row] < ws60r[ws15r last peak row], on a new extremum row',
                yes_if=STD2 + '; base = every new extremum of the three lines on these rules (same kind, at level); ALSO precision > entry 61 (0.975 / 0.980) AND stable median lead >= 400 min AND events_predicted >= 15 on both tables',
                make=h3.by_kind(ideas3.any_new(L, {'ws30r': 'seamj'}, {'ws30r': 'seamj'}, ideas3.t_2h_under23, h2read_p), under, 'over77'),
                yes_fn=yes(lambda r, b: r['1min']['precision'] > 0.975 and r['3min']['precision'] > 0.980
                           and h3.both(r, lambda x: x['events_predicted'] >= 15) and both_ge(r, 'stable_median_lead_min', 400, 400)))


# ---------------------------------------------------------------- 97
@idea(97)
def i97():
    return dict(idea='union of the two families: entry 61 (ws3r, ws15r, ws30r + side + both ws60r 2 h reads, 15 events at 465 min) and entry 88 (ws3r, ws15r, ws30r + armed + follow at ws15r\'s row OR slow-first, read on every row, 17 events); every fire of either',
                lines=L3 + ['ws60r'], extremum_rule='entry 61: ws30r seamj, ws3r and ws15r seg; entry 88: seg on all three',
                condition='entry 61 fires OR entry 88 fires (each as banked)',
                yes_if=STD2 + '; base = every new extremum of the three lines (entry 61\'s rules, same kind, at level); ALSO precision >= 0.94, events_predicted = 17 AND stable median lead > entry 88 (273 / 273 min) on both tables',
                make=h3.union(ideas3.IDEAS[61]()['make'], IDEAS[88]()['make']),
                yes_fn=yes(lambda r, b: h3.both(r, lambda x: x['precision'] >= 0.94 and x['events_predicted'] == 17)
                           and r['1min']['stable_median_lead_min'] > 273 and r['3min']['stable_median_lead_min'] > 273))


# ---------------------------------------------------------------- 98
@idea(98)
def i98():
    return dict(idea='entry 97 with the single-line 2 h-read member: union of entry 65 (every new ws3r extremum + side + both ws60r 2 h reads, 536 / 534 min) and entry 88 (armed + follow OR slow-first on ws3r, ws15r, ws30r, every row)',
                lines=L3 + ['ws60r'], extremum_rule='seg on all three lines',
                condition='entry 65 fires OR entry 88 fires (each as banked)',
                yes_if=STD2 + '; base = every new extremum of ws3r (entry 65\'s base, same kind, at level); ALSO precision >= 0.93, events_predicted = 17 AND stable median lead > entry 97 (457 / 459 min) on both tables',
                make=h3.union(ideas3.IDEAS[65]()['make'], IDEAS[88]()['make']),
                yes_fn=yes(lambda r, b: h3.both(r, lambda x: x['precision'] >= 0.93 and x['events_predicted'] == 17)
                           and r['1min']['stable_median_lead_min'] > 457 and r['3min']['stable_median_lead_min'] > 459))


# ---------------------------------------------------------------- 99
@idea(99)
def i99():
    return dict(idea='control for entries 97 / 98: union of entry 68 (no line: the ws60r 2 h reads alone, fired on the row each turns on) and entry 88 (the lines + armed family); tests whether the lines inside 61 / 65 add anything once 88 carries the lines',
                lines=L3 + ['ws60r'], extremum_rule='entry 68: none; entry 88: seg on all three lines',
                condition='entry 68 fires OR entry 88 fires (each as banked)',
                yes_if=STD2 + '; base = every seg extremum of ws3r, ws15r, ws30r (entry 68\'s base, same kind, at level); ALSO precision >= entry 97 (0.957 / 0.961), events_predicted = 17 AND stable median lead >= entry 97 (457 / 459 min) on both tables (yes = the lines inside 61 add nothing over the ws60r reads)',
                make=h3.union(ideas3.IDEAS[68]()['make'], IDEAS[88]()['make']),
                yes_fn=yes(lambda r, b: r['1min']['precision'] >= 0.957 and r['3min']['precision'] >= 0.961
                           and h3.both(r, lambda x: x['events_predicted'] == 17) and both_ge(r, 'stable_median_lead_min', 457, 459)))


# ---------------------------------------------------------------- 100
def w60_follow_known(line):
    """ws60r at the row past ws60r at the row `line`'s last extremum became KNOWN (its cross back over / under 50)."""
    def ft(d, S):
        ki = S[line]['ki']; w = d['ws60r']; ok = ki >= 0
        return ok & (w > w[np.where(ok, ki, 0)])
    def fp(d, S):
        ki = S[line]['ki']; w = d['ws60r']; ok = ki >= 0
        return ok & (w < w[np.where(ok, ki, 0)])
    return ft, fp


@idea(100)
def i100():
    ft, fp = w60_follow_known('ws15r')
    return dict(idea='x-axis position of the follow read: entry 87 with ws60r compared at the row ws15r\'s last extremum became KNOWN (its cross back over / under 50) instead of at the extremum\'s own row (tests whether the extremum\'s x-position is the load-bearing point)',
                lines=L3 + ['ws60r'], extremum_rule=SEG + '; the follow row = ws15r\'s known row (its cross back)',
                condition='all three troughs AND over77 armed AND ws60r[row] > ws60r[ws15r last trough known row] -> over77; peaks mirrored -> under23; fired on every new known extremum row where it holds AND on every row where it turns on (the known row itself never holds: ws60r equals itself); ' + ARMED,
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= entry 87 (0.942 / 0.948), events_predicted = 17 AND stable median lead >= entry 87 (249 / 249 min) on both tables (yes = the known row is as good a point as the extremum row)',
                make=onset(AND(armed_t, ft), AND(armed_p, fp), L3),
                yes_fn=yes(lambda r, b: r['1min']['precision'] >= 0.942 and r['3min']['precision'] >= 0.948
                           and h3.both(r, lambda x: x['events_predicted'] == 17) and both_ge(r, 'stable_median_lead_min', 249, 249)))

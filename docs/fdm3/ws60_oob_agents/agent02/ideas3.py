"""agent02 ideas, sitting 3 (ledger 51-75), HIS 1129 rules: D.events 50-crossed (17 events per table), base at ws60r
level (h2.level_base), the seam jump (BRIEF READ FIRST item 4). run: python3 ideas3.py N [bank 'learned text'].
Every idea's yes_if is written in its block BEFORE it is run. Scoring: h2 docstring. Builders: h3."""
import sys

import numpy as np

import h2
import h3
from h3 import STD2, L5, combo, side_t, side_p, h2read_p, yes_and, both

IDEAS = {}


def idea(n):
    def w(f):
        IDEAS[n] = f
        return f
    return w


SEAM5 = ('seam5: after the cross under 50 the trough is KNOWN at the end row of the first seam window of the line\'s own '
         'TF inside the segment whose direction is up (window = the rows 5 to 10 min after the seam: 1min hh:05..hh:09, '
         '3min hh:06..hh:09 for a seam at hh:00; direction = line at the last window row minus at the first); trough = '
         'the running min from the cross to that row; else known at the cross back over 50 (seg). peak mirrored; one per 50-segment')


# ---------------------------------------------------------------- 51
@idea(51)
def i51():
    L = ['ws3r', 'ws15r', 'ws30r']
    R = {'ws15r': ('seam5', None), 'ws30r': ('seam5', None)}
    return dict(idea='entry 45 (ws3r + ws15r + ws30r, side, 2 h read) with the seam jump: ws15r and ws30r troughs (peaks) known at their first post-seam window that turns up (down) inside the 50-segment',
                lines=L + ['ws60r'], extremum_rule='ws15r, ws30r: ' + SEAM5 + '; ws3r: seg (min inside the 50-segment, known at the cross back)',
                condition='on a row where one of the three gets a new known extremum: all three troughs AND ws60r < 50 -> over77; all three peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77 -> under23',
                yes_if=STD2 + '; base = every new extremum of the three lines on their rules (same kind, at level); ALSO precision >= 0.90 AND stable median lead > entry 45 (354 / 354 min) on both tables',
                make=combo(L, R, side_t, h2read_p),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.90 and x['stable_median_lead_min'] > 354)))


# ---------------------------------------------------------------- 52
@idea(52)
def i52():
    L = ['ws3r', 'ws15r', 'ws30r']
    R = {'ws30r': ('seam5', None)}
    return dict(idea='entry 51 with the seam jump on ws30r only: ws30r trough (peak) known at its first post-seam window that turns up (down) inside the 50-segment; ws3r and ws15r on seg',
                lines=L + ['ws60r'], extremum_rule='ws30r: ' + SEAM5 + '; ws3r, ws15r: seg',
                condition='entry 45 condition: all three troughs AND ws60r < 50 -> over77; all three peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77 -> under23; on a row where one of the three gets a new known extremum',
                yes_if=STD2 + '; base = every new extremum of the three lines on their rules (same kind, at level); ALSO precision >= 0.90 AND stable median lead > entry 45 (354 / 354 min) on both tables',
                make=combo(L, R, side_t, h2read_p),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.90 and x['stable_median_lead_min'] > 354)))


# ---------------------------------------------------------------- 53
@idea(53)
def i53():
    L = ['ws3r', 'ws15r', 'ws30r']
    R = {'ws30r': (('seg', 'seam5'), None)}
    return dict(idea='entry 52 with the seam jump on ws30r peaks only: a ws30r peak is known at its first post-seam window that turns down inside the above-50 segment; ws30r troughs stay on seg (known at the cross back over 50)',
                lines=L + ['ws60r'], extremum_rule='ws30r troughs: seg; ws30r peaks: ' + SEAM5 + ' (mirrored for the peak); ws3r, ws15r: seg',
                condition='entry 45 condition: all three troughs AND ws60r < 50 -> over77; all three peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77 -> under23; on a row where one of the three gets a new known extremum',
                yes_if=STD2 + '; base = every new extremum of the three lines on their rules (same kind, at level); ALSO precision >= 0.92 AND stable median lead > entry 45 (354 / 354 min) on both tables',
                make=combo(L, R, side_t, h2read_p),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.92 and x['stable_median_lead_min'] > 354)))


# ---------------------------------------------------------------- 54
@idea(54)
def i54():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='each kind on its own ws30r rule: over77 from entry 45 (ws30r troughs on seg), under23 from entry 53 (ws30r peaks seam-known); the two kinds read separate ws30r states',
                lines=L + ['ws60r'], extremum_rule='over77 side: all three lines seg; under23 side: ws30r peaks ' + SEAM5 + ' (mirrored for the peak), ws3r, ws15r seg',
                condition='over77: on a new seg extremum row, all three seg troughs AND ws60r < 50; under23: on a new extremum row of the entry-53 states, all three peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77',
                yes_if=STD2 + '; base = every new extremum of the three lines: troughs on seg, peaks on the entry-53 rules (same kind, at level); ALSO precision >= 0.92, events_predicted >= 14 AND stable median lead > entry 45 (354 / 354 min) on both tables',
                make=h3.by_kind(combo(L, None, side_t, h2read_p), combo(L, {'ws30r': (('seg', 'seam5'), None)}, side_t, h2read_p), 'both'),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.92 and x['events_predicted'] >= 14 and x['stable_median_lead_min'] > 354)))


# ---------------------------------------------------------------- 55
R53 = {'ws30r': (('seg', 'seam5'), None)}


def p15_over_30(d, S):
    return h2read_p(d, S) & (S['ws15r']['val'] > S['ws30r']['val'])


@idea(55)
def i55():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='entry 54 plus depth across lines on the under23 side: ws15r\'s last peak is higher than ws30r\'s last peak (the faster line\'s peak deeper)',
                lines=L + ['ws60r'], extremum_rule='as entry 54: over77 side all seg; under23 side ws30r peaks seam5, ws3r and ws15r seg; peak depth = the peak value',
                condition='over77: as entry 54; under23: entry 54 under23 condition AND ws15r last peak val > ws30r last peak val',
                yes_if=STD2 + '; base = as entry 54; ALSO precision >= 0.92, events_predicted >= 14 AND stable median lead > entry 45 (354 / 354 min) on both tables',
                make=h3.by_kind(combo(L, None, side_t, h2read_p), combo(L, R53, side_t, p15_over_30), 'both'),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.92 and x['events_predicted'] >= 14 and x['stable_median_lead_min'] > 354)))


# ---------------------------------------------------------------- 56
def p15_over_30_no2h(d, S):
    return side_p(d, S) & (S['ws15r']['val'] > S['ws30r']['val'])


@idea(56)
def i56():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='entry 55 with the 2 h ws60r read dropped on the under23 side: the cross-line depth (ws15r last peak higher than ws30r last peak) replaces it; ws60r read only for its side of 50',
                lines=L + ['ws60r'], extremum_rule='as entry 54',
                condition='over77: as entry 54 (all three seg troughs AND ws60r < 50); under23: all three peaks (ws30r seam5 peak) AND ws60r > 50 AND ws15r last peak val > ws30r last peak val',
                yes_if=STD2 + '; base = as entry 54; ALSO precision >= 0.90, events_predicted >= 14 AND stable median lead > entry 45 (354 / 354 min) on both tables',
                make=h3.by_kind(combo(L, None, side_t, h2read_p), combo(L, R53, side_t, p15_over_30_no2h), 'both'),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.90 and x['events_predicted'] >= 14 and x['stable_median_lead_min'] > 354)))


# ---------------------------------------------------------------- 57
def p30_2h_over77(d, S):
    return side_p(d, S) & (h3.lb_max(d['ws30r'], h2.LB[d['k']]) > 77)


@idea(57)
def i57():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='entry 54 with the 2 h read moved from ws60r to ws30r on the under23 side: under23 needs ws30r to have been over 77 at some row in the 2 hour lookback (the depth of ws30r\'s actual peak, his 2 hour lookback)',
                lines=L + ['ws60r'], extremum_rule='as entry 54; ws30r depth = max of ws30r over rows T-2h .. T',
                condition='over77: as entry 54; under23: all three peaks (ws30r seam5 peak) AND ws60r > 50 AND max(ws30r over 2 h) > 77',
                yes_if=STD2 + '; base = as entry 54; ALSO precision >= 0.90, events_predicted >= 14 AND stable median lead > entry 45 (354 / 354 min) on both tables',
                make=h3.by_kind(combo(L, None, side_t, h2read_p), combo(L, R53, side_t, p30_2h_over77), 'both'),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.90 and x['events_predicted'] >= 14 and x['stable_median_lead_min'] > 354)))


# ---------------------------------------------------------------- 58
SEAMJ = SEAM5.replace('seam5:', 'seamj:').replace("(window = the rows 5 to 10 min after the seam: 1min hh:05..hh:09, 3min hh:06..hh:09 for a seam at hh:00; direction = line at the last window row minus at the first)",
                                                  "(window = from the first row after the seam, the jump row, to the last row inside 10 min: 1min hh:00..hh:09, 3min hh:00..hh:09 for a seam at hh:00; direction = line at the last window row minus at the jump row)")


@idea(58)
def i58():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='entry 54 with the literal post-jump reading: a ws30r peak is known at its first seam window whose direction from the jump row to 10 min after the seam is down (entry 54 used the 5-10 min rows only)',
                lines=L + ['ws60r'], extremum_rule='over77 side all seg; under23 side ws30r peaks ' + SEAMJ + ' (mirrored for the peak), ws3r, ws15r seg',
                condition='as entry 54 (over77: seg troughs AND ws60r < 50; under23: peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77)',
                yes_if=STD2 + '; base = troughs seg, peaks on this rule (same kind, at level); ALSO precision >= 0.92, events_predicted >= 14 AND stable median lead > entry 45 (354 / 354 min) on both tables',
                make=h3.by_kind(combo(L, None, side_t, h2read_p), combo(L, {'ws30r': (('seg', 'seamj'), None)}, side_t, h2read_p), 'both'),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.92 and x['events_predicted'] >= 14 and x['stable_median_lead_min'] > 354)))


# ---------------------------------------------------------------- 59
def t_2h_under23(d, S):
    return side_t(d, S) & (h3.lb_min(d['ws60r'], h2.LB[d['k']]) < 23)


@idea(59)
def i59():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='entry 58 with the seam jump on the over77 side too: ws30r troughs known at their first post-jump window that turns up, guarded by the mirrored 2 h read (ws60r under 23 at some row in the 2 hour lookback)',
                lines=L + ['ws60r'], extremum_rule='over77 side: ws30r troughs ' + SEAMJ + ', ws30r peaks seg, ws3r and ws15r seg; under23 side: as entry 58',
                condition='over77: all three troughs AND ws60r < 50 AND min(ws60r over 2 h) < 23; under23: as entry 58 (peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77)',
                yes_if=STD2 + '; base = troughs and peaks on this idea\'s rules (same kind, at level); ALSO precision >= 0.92, events_predicted >= 14 AND stable median lead > entry 58 (416 / 417 min) on both tables',
                make=h3.by_kind(combo(L, {'ws30r': (('seamj', 'seg'), None)}, t_2h_under23, h2read_p), combo(L, {'ws30r': (('seg', 'seamj'), None)}, side_t, h2read_p), 'both'),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.92 and x['events_predicted'] >= 14 and x['stable_median_lead_min'] > 416)))


# ---------------------------------------------------------------- 60
def any_new(lines, rules_t, rules_p, tcond, pcond):
    """fires on every new extremum of any line in `lines` (its own kind) when the ws60r reads hold; no all-lines state.
    rules_t / rules_p: the per-line rules used for troughs / peaks."""
    def make(d):
        out, base = [], []
        for L in lines:
            St = h3.get_state(d, L, rules_t.get(L, 'seg'))
            Sp = h3.get_state(d, L, rules_p.get(L, 'seg'))
            tm = tcond(d, None); pm = pcond(d, None)
            for e in St['ex']:
                if e['kind'] == 'trough':
                    base.append((e['ki'], 'over77'))
                    if tm[e['ki']]:
                        out.append((e['ki'], 'over77'))
            for e in Sp['ex']:
                if e['kind'] == 'peak':
                    base.append((e['ki'], 'under23'))
                    if pm[e['ki']]:
                        out.append((e['ki'], 'under23'))
        return sorted(set(out)), base
    return make


@idea(60)
def i60():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='the entry-59 ws60r reads on every single new extremum of ws3r, ws15r or ws30r, without the all-three state: a new trough while ws60r < 50 AND ws60r under 23 in the 2 h lookback -> over77; a new peak while ws60r > 50 AND ws60r over 77 in the 2 h lookback -> under23',
                lines=L + ['ws60r'], extremum_rule='per line, as entry 59: ws30r troughs and peaks seamj, ws3r and ws15r seg',
                condition='each new extremum on its own (no other line read): trough AND ws60r < 50 AND min(ws60r over 2 h) < 23 -> over77; peak AND ws60r > 50 AND max(ws60r over 2 h) > 77 -> under23',
                yes_if=STD2 + '; base = every new extremum of the three lines on these rules (same kind, at level); ALSO precision >= entry 59 (0.961 / 0.968) AND stable median lead >= entry 59 (460 / 459 min) on both tables (yes = the all-three state adds nothing over the ws60r reads)',
                make=any_new(L, {'ws30r': 'seamj'}, {'ws30r': 'seamj'}, t_2h_under23, h2read_p),
                yes_fn=yes_and(lambda r, b: r['1min']['precision'] >= 0.961 and r['3min']['precision'] >= 0.968
                               and r['1min']['stable_median_lead_min'] >= 460 and r['3min']['stable_median_lead_min'] >= 459))


# ---------------------------------------------------------------- 61
@idea(61)
def i61():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='over77 from entry 60 (any single new trough of ws3r, ws15r or ws30r with the mirrored 2 h read), under23 from entry 59 (the all-three peak state with the 2 h read)',
                lines=L + ['ws60r'], extremum_rule='ws30r troughs and peaks seamj (as entry 59), ws3r and ws15r seg',
                condition='over77: a new trough of any of the three AND ws60r < 50 AND min(ws60r over 2 h) < 23; under23: all three last known extremums peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77, on a new extremum row',
                yes_if=STD2 + '; base = every new extremum of the three lines on these rules (same kind, at level); ALSO precision >= entry 59 (0.961 / 0.968) AND stable median lead > entry 59 (460 / 459 min) on both tables',
                make=h3.by_kind(any_new(L, {'ws30r': 'seamj'}, {'ws30r': 'seamj'}, t_2h_under23, h2read_p),
                                combo(L, {'ws30r': (('seg', 'seamj'), None)}, side_t, h2read_p), 'over77'),
                yes_fn=yes_and(lambda r, b: r['1min']['precision'] >= 0.961 and r['3min']['precision'] >= 0.968
                               and r['1min']['stable_median_lead_min'] > 460 and r['3min']['stable_median_lead_min'] > 459))


# ---------------------------------------------------------------- 62
def w60_seamdir(d, mode='seam5'):
    return h3.seam_dir(d, 'ws60r', 60, mode)[0]


def t_side_w60up(d, S):
    return side_t(d, S) & (w60_seamdir(d) > 0)


def p_side_w60dn(d, S):
    return side_p(d, S) & (w60_seamdir(d) < 0)


@idea(62)
def i62():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='lines-only (no ws60r 2 h read): ws3r + ws15r + ws30r state on ws60r\'s side of 50, kept when ws60r\'s own last post-seam direction (the HIS 1129 seam jump on the 60-min seam) points the predicted way: up for over77, down for under23',
                lines=L + ['ws60r'], extremum_rule='seg (min / max inside the 50-segment, known at the cross back), per line; ws60r direction: ws60r at hh:09 minus at hh:05 (1min) / hh:09 minus hh:06 (3min) after each 60-min seam, known at hh:09, held to the next',
                condition='on a row where one of the three gets a new known extremum: all three troughs AND ws60r < 50 AND ws60r last post-seam direction up -> over77; all three peaks AND ws60r > 50 AND direction down -> under23',
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= 0.90 AND stable median lead >= 300 min on both tables',
                make=combo(L, None, t_side_w60up, p_side_w60dn),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.90 and x['stable_median_lead_min'] >= 300)))


# ---------------------------------------------------------------- 63
def never(d, S):
    return np.zeros(len(d['ws60r']), bool)


@idea(63)
def i63():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='entry 61 plus a second over77 branch with no 2 h read: the five-line trough state (all five last known extremums troughs, seg) while ws60r is under 50 also predicts over77 (aimed at an over77 that follows an over77, which the mirrored 2 h read cannot see)',
                lines=L5 + ['ws60r'], extremum_rule='entry 61 rules; the five-line branch: seg on all five',
                condition='entry 61 fires, plus: on a row where one of the five gets a new seg extremum, all five troughs AND ws60r < 50 -> over77',
                yes_if=STD2 + '; base = as entry 61; ALSO events_predicted >= 16, precision >= 0.95 AND stable median lead >= entry 61 (465 / 465 min) on both tables',
                make=h3.union(IDEAS[61]()['make'], combo(L5, None, side_t, never)),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['events_predicted'] >= 16 and x['precision'] >= 0.95 and x['stable_median_lead_min'] >= 465)))


# ---------------------------------------------------------------- 64
@idea(64)
def i64():
    return dict(idea='lines-only seam jump: entry 29 (all five lines, ws60r side of 50 only, no 2 h read) with ws30r peaks known at their first post-jump window that turns down (seamj); troughs and the other lines on seg',
                lines=L5 + ['ws60r'], extremum_rule='ws30r peaks ' + SEAMJ + ' (mirrored for the peak); ws30r troughs and ws3r, ws5r, ws10r, ws15r: seg',
                condition='on a row where one of the five gets a new known extremum: all five troughs AND ws60r < 50 -> over77; all five peaks AND ws60r > 50 -> under23',
                yes_if=STD2 + '; base = every new extremum of the five lines on these rules (same kind, at level); ALSO precision >= 0.90 AND stable median lead > entry 29 (323 / 324 min) on both tables',
                make=combo(L5, {'ws30r': (('seg', 'seamj'), None)}, side_t, side_p),
                yes_fn=yes_and(lambda r, b: r['1min']['precision'] >= 0.90 and r['3min']['precision'] >= 0.90
                               and r['1min']['stable_median_lead_min'] > 323 and r['3min']['stable_median_lead_min'] > 324))


# ---------------------------------------------------------------- 65
@idea(65)
def i65():
    return dict(idea='a single line: every new ws3r extremum with the entry-59 ws60r reads: a new ws3r trough while ws60r < 50 AND ws60r under 23 in the 2 h lookback -> over77; a new ws3r peak while ws60r > 50 AND ws60r over 77 in the 2 h lookback -> under23',
                lines=['ws3r', 'ws60r'], extremum_rule='seg on ws3r (min / max inside the 50-segment, known at the cross back)',
                condition='at each ws3r known row: trough AND ws60r < 50 AND min(ws60r over 2 h) < 23 -> over77; peak AND ws60r > 50 AND max(ws60r over 2 h) > 77 -> under23',
                yes_if=STD2 + '; base = every ws3r extremum (same kind, at level); ALSO precision >= 0.93 AND stable median lead >= entry 60 (536 / 534 min) on both tables',
                make=any_new(['ws3r'], {}, {}, t_2h_under23, h2read_p),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.93) and r['1min']['stable_median_lead_min'] >= 536
                               and r['3min']['stable_median_lead_min'] >= 534))


# ---------------------------------------------------------------- 66
def x30_before_15(d, S):
    return (S['ws30r']['xi'] >= 0) & (S['ws15r']['xi'] >= 0) & (S['ws30r']['xi'] < S['ws15r']['xi'])


@idea(66)
def i66():
    return dict(idea='x-axis order of extremums (his note on positioning): entry 29 (five lines, ws60r side only) kept when ws30r\'s last extremum row is earlier than ws15r\'s last extremum row (the slower line turned first)',
                lines=L5 + ['ws60r'], extremum_rule='seg on all five; extremum row = the min / max row inside the 50-segment',
                condition='entry 29 condition (all five troughs AND ws60r < 50 -> over77; all five peaks AND ws60r > 50 -> under23) AND ws30r last extremum row < ws15r last extremum row',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision > entry 29 (0.903 / 0.886) AND events_predicted >= 14 on both tables',
                make=combo(L5, None, lambda d, S: side_t(d, S) & x30_before_15(d, S), lambda d, S: side_p(d, S) & x30_before_15(d, S)),
                yes_fn=yes_and(lambda r, b: r['1min']['precision'] > 0.903 and r['3min']['precision'] > 0.886
                               and both(r, lambda x: x['events_predicted'] >= 14)))


# ---------------------------------------------------------------- 67
@idea(67)
def i67():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='entry 66\'s x-axis order on the three-line state: ws3r + ws15r + ws30r with ws60r side only (no 2 h read), kept when ws30r\'s last extremum row is earlier than ws15r\'s',
                lines=L + ['ws60r'], extremum_rule='seg on all three; extremum row = the min / max row inside the 50-segment',
                condition='on a row where one of the three gets a new known extremum: all three troughs AND ws60r < 50 -> over77; all three peaks AND ws60r > 50 -> under23; AND ws30r last extremum row < ws15r last extremum row',
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= 0.90, events_predicted >= 14 AND stable median lead >= 325 min (the same state with side only: 324.5 / 325.5) on both tables',
                make=combo(L, None, lambda d, S: side_t(d, S) & x30_before_15(d, S), lambda d, S: side_p(d, S) & x30_before_15(d, S)),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.90 and x['events_predicted'] >= 14 and x['stable_median_lead_min'] >= 325)))


# ---------------------------------------------------------------- 68
def reads_onset(d):
    """no line: over77 on each row where (ws60r < 50 AND min(ws60r over 2 h) < 23) turns on (held on this row, not on
    the row before); under23 where (ws60r > 50 AND max(ws60r over 2 h) > 77) turns on. base: every seg extremum of
    ws3r, ws15r, ws30r (the brief's base is an extremum base)."""
    t = t_2h_under23(d, None); p = h2read_p(d, None)
    on_t = t & ~np.r_[False, t[:-1]]; on_p = p & ~np.r_[False, p[:-1]]
    out = [(int(i), 'over77') for i in np.flatnonzero(on_t)] + [(int(i), 'under23') for i in np.flatnonzero(on_p)]
    base = []
    for L in ('ws3r', 'ws15r', 'ws30r'):
        base += h2.ext_preds(h2.extremums(d, L, 'seg'))
    return sorted(out), base


@idea(68)
def i68():
    return dict(idea='reference with no line: the entry-59 ws60r reads alone, fired on the row each read turns on; tests whether the lines\' extremums add anything to entry 61 beyond the ws60r reads',
                lines=['ws60r'], extremum_rule='none (no line extremum); fire rows = the onset rows of the ws60r reads',
                condition='over77 on the row (ws60r < 50 AND min(ws60r over 2 h) < 23) turns on; under23 on the row (ws60r > 50 AND max(ws60r over 2 h) > 77) turns on',
                yes_if=STD2 + '; base = every seg extremum of ws3r, ws15r, ws30r (same kind, at level); ALSO precision >= entry 61 (0.975 / 0.980) AND stable median lead >= entry 61 (465 / 465 min) on both tables (yes = the lines add nothing to 61)',
                make=reads_onset,
                yes_fn=yes_and(lambda r, b: r['1min']['precision'] >= 0.975 and r['3min']['precision'] >= 0.980
                               and both(r, lambda x: x['stable_median_lead_min'] >= 465)))


# ---------------------------------------------------------------- 69
@idea(69)
def i69():
    L = ['ws3r', 'ws15r', 'ws30r']
    R = {x: ('lbx', None) for x in L}
    return dict(idea='entry 67 with the brief\'s 2 hour lookback extremum: each line\'s trough (peak) is the min (max) over the 2 h lookback at the row it crosses back over (under) 50, and the slow-first order reads those rows: ws30r\'s actual extremum row earlier than ws15r\'s',
                lines=L + ['ws60r'], extremum_rule='lbx: at the row the line crosses back over 50 (under 50) the trough (peak) = the min (max) over rows known-2h .. known, KNOWN at that row; a repeat of the previous same-kind extremum row is not new and is dropped',
                condition='on a row where one of the three gets a new known extremum: all three troughs AND ws60r < 50 -> over77; all three peaks AND ws60r > 50 -> under23; AND ws30r last extremum row < ws15r last extremum row',
                yes_if=STD2 + '; base = every new lbx extremum of the three lines (same kind, at level); ALSO precision >= 0.90, events_predicted >= 14 AND stable median lead >= 325 min on both tables',
                make=combo(L, R, lambda d, S: side_t(d, S) & x30_before_15(d, S), lambda d, S: side_p(d, S) & x30_before_15(d, S)),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.90 and x['events_predicted'] >= 14 and x['stable_median_lead_min'] >= 325)))


# ---------------------------------------------------------------- 70
@idea(70)
def i70():
    return dict(idea='entry 29 (five lines + side, no 2 h read) with the slow-first order on the under23 side only: all five troughs while ws60r < 50 -> over77 (as entry 29); all five peaks while ws60r > 50 AND ws30r\'s last peak row earlier than ws15r\'s last peak row -> under23',
                lines=L5 + ['ws60r'], extremum_rule='seg on all five; extremum row = the max row inside the 50-segment',
                condition='on a row where one of the five gets a new known extremum: all five troughs AND ws60r < 50 -> over77; all five peaks AND ws60r > 50 AND ws30r last peak row < ws15r last peak row -> under23',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision >= 0.93, events_predicted >= 14 AND stable median lead >= entry 29 (323 / 324 min) on both tables',
                make=combo(L5, None, side_t, lambda d, S: side_p(d, S) & x30_before_15(d, S)),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.93 and x['events_predicted'] >= 14)
                               and r['1min']['stable_median_lead_min'] >= 323 and r['3min']['stable_median_lead_min'] >= 324))


# ---------------------------------------------------------------- 71
HELD = ('held2h: after the cross under 50 the trough is the running min since the cross, KNOWN at the first row where '
        'that min has held for the 2 hour lookback (no lower value for 2 h: 120 rows 1min, 40 rows 3min) inside the '
        'below-50 segment; else known at the cross back over 50 with the segment min (seg). peak mirrored; one per 50-segment')


@idea(71)
def i71():
    return dict(idea='the brief\'s 2 hour lookback read as a hold: entry 29 (five lines + side, no 2 h ws60r read) with each line\'s trough (peak) known once it has stayed the min (max) for 2 hours, before the cross back over (under) 50 when the segment is long enough',
                lines=L5 + ['ws60r'], extremum_rule=HELD,
                condition='on a row where one of the five gets a new known extremum: all five troughs AND ws60r < 50 -> over77; all five peaks AND ws60r > 50 -> under23',
                yes_if=STD2 + '; base = every new held2h extremum of the five lines (same kind, at level); ALSO precision >= 0.88 AND stable median lead > entry 29 (323 / 324 min) on both tables',
                make=combo(L5, {x: ('held2h', None) for x in L5}, side_t, side_p),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.88)
                               and r['1min']['stable_median_lead_min'] > 323 and r['3min']['stable_median_lead_min'] > 324))


# ---------------------------------------------------------------- 72
def opp30_t(d, S):
    return side_t(d, S) & (S['ws30r']['opp_val'] >= 77)


def opp30_p(d, S):
    return side_p(d, S) & (S['ws30r']['opp_val'] <= 23)


@idea(72)
def i72():
    return dict(idea='depth of the opposite extremum: entry 29 (five lines + side, no 2 h read) kept when ws30r\'s previous peak (the one before its current trough) reached over 77, for over77; when ws30r\'s previous trough reached under 23, for under23',
                lines=L5 + ['ws60r'], extremum_rule='seg on all five; ws30r previous opposite extremum = the last ws30r peak known before the current trough (trough before the current peak)',
                condition='entry 29 condition AND ws30r previous peak val >= 77 (over77) / ws30r previous trough val <= 23 (under23)',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision > entry 29 (0.903 / 0.886) AND events_predicted >= 14 on both tables',
                make=combo(L5, None, opp30_t, opp30_p),
                yes_fn=yes_and(lambda r, b: r['1min']['precision'] > 0.903 and r['3min']['precision'] > 0.886
                               and both(r, lambda x: x['events_predicted'] >= 14)))


# ---------------------------------------------------------------- 73
@idea(73)
def i73():
    L = ['ws15r', 'ws30r']
    return dict(idea='the slow-first order on the ws15r + ws30r pair with ws60r side only (no 2 h read): both troughs while ws60r < 50 AND ws30r\'s trough row earlier than ws15r\'s -> over77; both peaks while ws60r > 50 AND ws30r\'s peak row earlier than ws15r\'s -> under23',
                lines=L + ['ws60r'], extremum_rule='seg on both; extremum row = the min / max row inside the 50-segment',
                condition='on a row where ws15r or ws30r gets a new known extremum: both troughs AND ws60r < 50 AND ws30r last trough row < ws15r last trough row -> over77; both peaks AND ws60r > 50 AND ws30r last peak row < ws15r last peak row -> under23',
                yes_if=STD2 + '; base = every new extremum of the two lines (same kind, at level); ALSO precision >= 0.90, events_predicted >= 14 AND stable median lead >= 325 min on both tables',
                make=combo(L, None, lambda d, S: side_t(d, S) & x30_before_15(d, S), lambda d, S: side_p(d, S) & x30_before_15(d, S)),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.90 and x['events_predicted'] >= 14 and x['stable_median_lead_min'] >= 325)))


# ---------------------------------------------------------------- 74
def x30_before_10(d, S):
    return (S['ws30r']['xi'] >= 0) & (S['ws10r']['xi'] >= 0) & (S['ws30r']['xi'] < S['ws10r']['xi'])


@idea(74)
def i74():
    return dict(idea='entry 66 with ws10r in place of ws15r: entry 29 (five lines + side) kept when ws30r\'s last extremum row is earlier than ws10r\'s (tests whether the slow-first lift is specific to ws15r)',
                lines=L5 + ['ws60r'], extremum_rule='seg on all five; extremum row = the min / max row inside the 50-segment',
                condition='entry 29 condition AND ws30r last extremum row < ws10r last extremum row',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision > entry 29 (0.903 / 0.886) AND events_predicted >= 12 on both tables',
                make=combo(L5, None, lambda d, S: side_t(d, S) & x30_before_10(d, S), lambda d, S: side_p(d, S) & x30_before_10(d, S)),
                yes_fn=yes_and(lambda r, b: r['1min']['precision'] > 0.903 and r['3min']['precision'] > 0.886
                               and both(r, lambda x: x['events_predicted'] >= 12)))


# ---------------------------------------------------------------- 75
@idea(75)
def i75():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='slow-first on the armed frame: entry 47 (ws3r + ws15r + ws30r, kept for a kind whose next ws60r cross would count) with ws30r\'s last extremum row earlier than ws15r\'s',
                lines=L + ['ws60r'], extremum_rule='seg on all three; extremum row = the min / max row inside the 50-segment',
                condition='on a row where one of the three gets a new known extremum: all three troughs AND over77 armed AND ws30r last trough row < ws15r last trough row -> over77; all three peaks AND under23 armed AND ws30r last peak row < ws15r last peak row -> under23 (armed: ws60r under 50 since its last cross over 77 / over 50 since its last cross under 23)',
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= 0.92, events_predicted >= 14 AND stable median lead >= entry 47 (293 / 294 min) on both tables',
                make=combo(L, None, lambda d, S: h3.armed(d)[0] & x30_before_15(d, S), lambda d, S: h3.armed(d)[1] & x30_before_15(d, S)),
                yes_fn=yes_and(lambda r, b: both(r, lambda x: x['precision'] >= 0.92 and x['events_predicted'] >= 14)
                               and r['1min']['stable_median_lead_min'] >= 293 and r['3min']['stable_median_lead_min'] >= 294))

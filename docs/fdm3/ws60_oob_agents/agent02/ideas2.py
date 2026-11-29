"""agent02 ideas, sitting 2 (ledger 26-50), on the HIS 1129 rules: D.events 50-crossed (17 events per table) and the
base rate at ws60r's own level. run: python3 ideas2.py N [bank 'learned text'] -> prints both tables, appends entry N.
Every idea's yes_if is written in its block BEFORE it is run. Scoring: h2.py docstring; base: h2.level_base (the same
kind of extremum without the condition, split by ws60r above / below 50 at the known row, weighted by the idea's own
predictions of each kind and level)."""
import json
import sys

import numpy as np

import h2
from ideas import combo_make, completer_make, L5  # noqa: F401  (sitting-1 builders, unchanged)

STD2 = ('on BOTH tables: precision >= base at ws60r level (same kind, h2.level_base) + 0.10, correct >= 8, '
        'days_held >= 5 of 7 (held = day precision > day base at level, or day precision 1.0)')
IDEAS = {}


def idea(n):
    def w(f):
        IDEAS[n] = f
        return f
    return w


def lvl(d):
    return d['ws60r'] > 50


def preds_from(ex, cond):
    return [(e['ki'], 'over77' if e['kind'] == 'trough' else 'under23') for e in ex if cond(e)]


def first_rate(r):
    return r['first_correct'] / r['first_total'] if r['first_total'] else 0.0


# ---------------------------------------------------------------- 26
@idea(26)
def i26():
    def make(d):
        ex = h2.extremums(d, 'ws30r', 'seg')
        w = d['ws60r']
        c = lambda e: ((e['kind'] == 'trough' and e['val'] <= 23 and w[e['ki']] < 50) or
                       (e['kind'] == 'peak' and e['val'] >= 77 and w[e['ki']] > 50))
        return preds_from(ex, c), preds_from(ex, lambda e: True)
    return dict(idea='a ws30r trough that reached under 23, known while ws60r is under 50, predicts over77; a ws30r peak that reached over 77, known while ws60r is over 50, predicts under23',
                lines=['ws30r', 'ws60r'],
                extremum_rule='seg: after ws30r crosses under 50 the trough is the min inside the below-50 segment, KNOWN at the row ws30r crosses back over 50 (peak mirrored); one extremum per segment',
                condition='trough val <= 23 AND ws60r < 50 at the known row -> over77; peak val >= 77 AND ws60r > 50 at the known row -> under23; lasts until the next ws60r-to-oob',
                yes_if=STD2 + '; base = every ws30r extremum (same kind, at level)', make=make, yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 27
def follow_cond(d):
    w = d['ws60r']
    return lambda e: ((e['kind'] == 'trough' and w[e['ki']] > w[e['xi']]) or (e['kind'] == 'peak' and w[e['ki']] < w[e['xi']]))


@idea(27)
def i27():
    def make(d):
        ex = h2.extremums(d, 'ws30r', 'seg')
        return preds_from(ex, follow_cond(d)), preds_from(ex, lambda e: True)
    return dict(idea='a ws30r trough predicts over77 only when ws60r is higher at the row the trough is known than at the trough\'s own row (a peak: ws60r lower at the known row than at the peak\'s row)',
                lines=['ws30r', 'ws60r'],
                extremum_rule='seg (as entry 26): trough = min inside the ws30r below-50 segment, KNOWN at the cross back over 50; peak mirrored',
                condition='trough AND ws60r[known row] > ws60r[trough row] -> over77; peak AND ws60r[known row] < ws60r[peak row] -> under23',
                yes_if=STD2 + '; base = every ws30r extremum (same kind, at level)', make=make, yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 28
def opp_side(d, S):
    return d['ws60r'] < 50


def opp_side_p(d, S):
    return d['ws60r'] > 50


@idea(28)
def i28():
    L = ['ws10r', 'ws15r', 'ws30r']
    return dict(idea='entry 3 (ws10r, ws15r, ws30r all with a trough as the last known extremum) kept only while ws60r is under 50 for an over77 (all peaks: ws60r over 50 for an under23)',
                lines=L + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where one of the three gets a new known extremum: all three last known extremums troughs AND ws60r < 50 -> over77; all three peaks AND ws60r > 50 -> under23',
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level)',
                make=combo_make(L, tcond=opp_side, pcond=opp_side_p), yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 29
@idea(29)
def i29():
    return dict(idea='entry 28 with all five lines: ws3r, ws5r, ws10r, ws15r, ws30r all with a trough as the last known extremum while ws60r is under 50 -> over77 (all peaks while ws60r over 50 -> under23)',
                lines=L5 + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where one of the five gets a new known extremum: all five last known extremums troughs AND ws60r < 50 -> over77; all five peaks AND ws60r > 50 -> under23',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision above entry 28 (0.878 / 0.875) on both tables',
                make=combo_make(L5, tcond=opp_side, pcond=opp_side_p),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.878 and r['3min']['precision'] > 0.875)


# ---------------------------------------------------------------- 30
def completer_side(lines, who):
    def make(d):
        p, b = completer_make(lines, who)(d)
        w = d['ws60r']
        return [(T, k) for T, k in p if (k == 'over77' and w[T] < 50) or (k == 'under23' and w[T] > 50)], b
    return make


@idea(30)
def i30():
    return dict(idea='entry 29 fired only when the line that completes the five-line state is ws3r or ws5r (the fast line re-joins the slower lines already past 50), on the far side of ws60r\'s 50',
                lines=L5 + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='all five last known extremums troughs AND ws60r < 50 -> over77 (peaks AND ws60r > 50 -> under23), on a row where ws3r or ws5r gets a new known extremum',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision above entry 29 (0.903 / 0.886) on both tables',
                make=completer_side(L5, ['ws3r', 'ws5r']),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.903 and r['3min']['precision'] > 0.886)


# ---------------------------------------------------------------- 31
@idea(31)
def i31():
    return dict(idea='entry 29 fired only when the line that completes the five-line state is ws15r or ws30r (a slow line joins the fast lines already past 50), on the far side of ws60r\'s 50',
                lines=L5 + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='all five last known extremums troughs AND ws60r < 50 -> over77 (peaks AND ws60r > 50 -> under23), on a row where ws15r or ws30r gets a new known extremum',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision above entry 29 (0.903 / 0.886) on both tables',
                make=completer_side(L5, ['ws15r', 'ws30r']),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.903 and r['3min']['precision'] > 0.886)


# ---------------------------------------------------------------- 32
def follow30_t(d, S):
    xi = S['ws30r']['xi']
    w = d['ws60r']
    ok = xi >= 0
    return ok & (w > w[np.where(ok, xi, 0)]) & (w < 50)


def follow30_p(d, S):
    xi = S['ws30r']['xi']
    w = d['ws60r']
    ok = xi >= 0
    return ok & (w < w[np.where(ok, xi, 0)]) & (w > 50)


@idea(32)
def i32():
    return dict(idea='entry 29 plus x-axis position: ws60r is higher at the fire row than at the row of ws30r\'s last trough (for over77), lower than at the row of ws30r\'s last peak (for under23)',
                lines=L5 + ['ws60r'], extremum_rule='seg (as entry 26), per line; ws30r extremum row = the min / max row inside its 50-segment',
                condition='entry 29 condition AND ws60r[fire row] > ws60r[ws30r last trough row] (over77) / ws60r[fire row] < ws60r[ws30r last peak row] (under23)',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision above entry 29 (0.903 / 0.886) on both tables',
                make=combo_make(L5, tcond=follow30_t, pcond=follow30_p),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.903 and r['3min']['precision'] > 0.886)


# ---------------------------------------------------------------- 33
@idea(33)
def i33():
    return dict(idea='entry 29 with the entry-32 ws60r condition on the under23 side only: all five peaks while ws60r is over 50 AND ws60r lower than at the row of ws30r\'s last peak -> under23; the over77 side stays as entry 29',
                lines=L5 + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='all five troughs AND ws60r < 50 -> over77; all five peaks AND ws60r > 50 AND ws60r[fire row] < ws60r[ws30r last peak row] -> under23; on a row where one of the five gets a new known extremum',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision above entry 29 (0.903 / 0.886), events_predicted >= 14 and median lead > 288 min (entry 32) on both tables',
                make=combo_make(L5, tcond=opp_side, pcond=follow30_p),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.903 and r['3min']['precision'] > 0.886
                and min(r[k]['events_predicted'] for k in r) >= 14 and min(r[k]['median_lead_min'] for k in r) > 288)


# ---------------------------------------------------------------- 34
@idea(34)
def i34():
    return dict(idea='entry 29 with an earlier-known extremum: each line\'s trough is known at the first row it is 10 points above its running min since its cross under 50 (peak: 10 below its running max since the cross over 50)',
                lines=L5 + ['ws60r'], extremum_rule='rev k=10: after the cross under 50, the trough = running min, KNOWN at the first row >= 10 points above it (else at the cross back over 50); peak mirrored; one per 50-segment',
                condition='on a row where one of the five gets a new known extremum: all five last known extremums troughs AND ws60r < 50 -> over77; all five peaks AND ws60r > 50 -> under23',
                yes_if=STD2 + '; base = every new rev-10 extremum of the five lines (same kind, at level); ALSO precision >= 0.85 AND stable median lead > entry 29 (323 / 324 min) on both tables',
                make=combo_make(L5, rule='rev', k=10, tcond=opp_side, pcond=opp_side_p),
                yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['precision'] for k in r) >= 0.85
                and r['1min']['stable_median_lead_min'] > 323 and r['3min']['stable_median_lead_min'] > 324)


# ---------------------------------------------------------------- 35
L4 = ['ws5r', 'ws10r', 'ws15r', 'ws30r']


@idea(35)
def i35():
    return dict(idea='entry 29 without ws3r: ws5r, ws10r, ws15r, ws30r all with a trough as the last known extremum while ws60r is under 50 -> over77 (all peaks while ws60r over 50 -> under23)',
                lines=L4 + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where one of the four gets a new known extremum: all four troughs AND ws60r < 50 -> over77; all four peaks AND ws60r > 50 -> under23',
                yes_if=STD2 + '; base = every new extremum of the four lines (same kind, at level); ALSO precision above entry 29 (0.903 / 0.886) on both tables',
                make=combo_make(L4, tcond=opp_side, pcond=opp_side_p),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.903 and r['3min']['precision'] > 0.886)


# ---------------------------------------------------------------- 36
L4F = ['ws3r', 'ws5r', 'ws10r', 'ws15r']


@idea(36)
def i36():
    return dict(idea='entry 29 without ws30r: ws3r, ws5r, ws10r, ws15r all with a trough as the last known extremum while ws60r is under 50 -> over77 (all peaks while ws60r over 50 -> under23)',
                lines=L4F + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where one of the four gets a new known extremum: all four troughs AND ws60r < 50 -> over77; all four peaks AND ws60r > 50 -> under23',
                yes_if=STD2 + '; base = every new extremum of the four lines (same kind, at level); ALSO precision >= 0.85 AND median lead > entry 29 (359 / 360 min) on both tables',
                make=combo_make(L4F, tcond=opp_side, pcond=opp_side_p),
                yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['precision'] for k in r) >= 0.85
                and r['1min']['median_lead_min'] > 359 and r['3min']['median_lead_min'] > 360)


# ---------------------------------------------------------------- 37
@idea(37)
def i37():
    L = ['ws3r', 'ws30r']
    return dict(idea='the ws3r + ws30r pair on the far side of ws60r\'s 50: both with a trough as the last known extremum while ws60r is under 50 -> over77 (both peaks while ws60r over 50 -> under23)',
                lines=L + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where ws3r or ws30r gets a new known extremum: both troughs AND ws60r < 50 -> over77; both peaks AND ws60r > 50 -> under23',
                yes_if=STD2 + '; base = every new extremum of the two lines (same kind, at level)',
                make=combo_make(L, tcond=opp_side, pcond=opp_side_p), yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 38
@idea(38)
def i38():
    L = ['ws3r', 'ws30r']
    return dict(idea='entry 37 with the entry-33 condition on the under23 side: both peaks while ws60r is over 50 AND ws60r lower than at the row of ws30r\'s last peak -> under23; the over77 side stays as entry 37',
                lines=L + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where ws3r or ws30r gets a new known extremum: both troughs AND ws60r < 50 -> over77; both peaks AND ws60r > 50 AND ws60r[fire row] < ws60r[ws30r last peak row] -> under23',
                yes_if=STD2 + '; base = every new extremum of the two lines (same kind, at level); ALSO precision > 0.85 AND stable median lead > entry 29 (323 / 324 min) on both tables',
                make=combo_make(L, tcond=opp_side, pcond=follow30_p),
                yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['precision'] for k in r) > 0.85
                and r['1min']['stable_median_lead_min'] > 323 and r['3min']['stable_median_lead_min'] > 324)


# ---------------------------------------------------------------- 39
def mixed_make(lines, rules, tcond=None, pcond=None):
    """combo_make with a per-line extremum rule: rules = {line: (rule, k)}."""
    def make(d):
        S = {L: h2.state(d, L, *rules[L]) for L in lines}
        new = np.zeros(len(d['ws60r']), bool)
        for L in lines:
            new |= S[L]['new']
        tm = np.all([S[L]['kind'] == -1 for L in lines], axis=0)
        pm = np.all([S[L]['kind'] == 1 for L in lines], axis=0)
        if tcond is not None:
            tm &= tcond(d, S)
        if pcond is not None:
            pm &= pcond(d, S)
        base = []
        for L in lines:
            base += h2.ext_preds(S[L]['ex'])
        return h2.fire(d, tm, pm, new), base
    return make


@idea(39)
def i39():
    R = {L: ('seg', None) for L in L5}
    R['ws30r'] = ('rev', 10)
    return dict(idea='entry 29 with ws30r\'s extremum known early: ws30r\'s trough is known at the first row 10 points above its running min since its cross under 50 (peak mirrored); the four faster lines stay on the seg rule',
                lines=L5 + ['ws60r'], extremum_rule='ws30r: rev k=10 (as entry 34); ws3r, ws5r, ws10r, ws15r: seg (as entry 26)',
                condition='on a row where one of the five gets a new known extremum: all five last known extremums troughs AND ws60r < 50 -> over77; all five peaks AND ws60r > 50 -> under23',
                yes_if=STD2 + '; base = every new extremum of the five lines on their rules (same kind, at level); ALSO precision >= 0.88 AND stable median lead > entry 29 (323 / 324 min) on both tables',
                make=mixed_make(L5, R, tcond=opp_side, pcond=opp_side_p),
                yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['precision'] for k in r) >= 0.88
                and r['1min']['stable_median_lead_min'] > 323 and r['3min']['stable_median_lead_min'] > 324)


# ---------------------------------------------------------------- 40
def lb_max(x, lb):
    n = len(x)
    return np.array([x[max(0, i - lb):i + 1].max() for i in range(n)])


def w60_2h_over77(d, S):
    return (d['ws60r'] > 50) & (lb_max(d['ws60r'], h2.LB[d['k']]) > 77)


@idea(40)
def i40():
    return dict(idea='entry 29 with ws60r\'s own 2 hour depth on the under23 side: all five peaks while ws60r is over 50 AND ws60r was over 77 at some row in the 2 hour lookback -> under23; the over77 side stays as entry 29',
                lines=L5 + ['ws60r'], extremum_rule='seg (as entry 26), per line; ws60r depth = max of ws60r over rows T-2h .. T',
                condition='all five troughs AND ws60r < 50 -> over77; all five peaks AND ws60r > 50 AND max(ws60r over the 2 h lookback) > 77 -> under23; on a row where one of the five gets a new known extremum. NOTE: the ws60r 2 h max > 77 reads close to "ws60r crossed over 77 in the last 2 h"',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision > entry 33 (0.947 / 0.925), events_predicted >= 14 and stable median lead >= entry 29 (323 / 324 min) on both tables',
                make=combo_make(L5, tcond=opp_side, pcond=w60_2h_over77),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.947 and r['3min']['precision'] > 0.925
                and min(r[k]['events_predicted'] for k in r) >= 14 and r['1min']['stable_median_lead_min'] >= 323
                and r['3min']['stable_median_lead_min'] >= 324)


# ---------------------------------------------------------------- 41
@idea(41)
def i41():
    def make(d):
        ex = h2.extremums(d, 'ws30r', 'seg')
        w = d['ws60r']
        m = lb_max(w, h2.LB[d['k']])
        c = lambda e: ((e['kind'] == 'trough' and w[e['ki']] < 50) or
                       (e['kind'] == 'peak' and w[e['ki']] > 50 and m[e['ki']] > 77))
        return preds_from(ex, c), preds_from(ex, lambda e: True)
    return dict(idea='ws30r alone: a ws30r trough known while ws60r is under 50 -> over77; a ws30r peak known while ws60r is over 50 AND ws60r was over 77 in the 2 hour lookback -> under23',
                lines=['ws30r', 'ws60r'], extremum_rule='seg (as entry 26) on ws30r; ws60r depth = max over rows T-2h .. T',
                condition='at each ws30r known row: trough AND ws60r < 50 -> over77; peak AND ws60r > 50 AND max(ws60r over 2 h) > 77 -> under23',
                yes_if=STD2 + '; base = every ws30r extremum (same kind, at level)', make=make, yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 42
def onset_make(lines, tcond, pcond):
    """combo state read at every row: fires on a row where the condition holds AND (a line got a new known extremum
    on that row OR the condition did not hold on the row before) - the state also fires when the ws60r reads turn."""
    def make(d):
        S = {L: h2.state(d, L) for L in lines}
        new = np.zeros(len(d['ws60r']), bool)
        for L in lines:
            new |= S[L]['new']
        tm = np.all([S[L]['kind'] == -1 for L in lines], axis=0) & tcond(d, S)
        pm = np.all([S[L]['kind'] == 1 for L in lines], axis=0) & pcond(d, S)
        on_t = tm & (new | ~np.r_[False, tm[:-1]])
        on_p = pm & (new | ~np.r_[False, pm[:-1]])
        out = []
        for T in np.flatnonzero(on_t | on_p):
            out.append((int(T), 'over77' if on_t[T] else 'under23'))
        base = []
        for L in lines:
            base += h2.ext_preds(S[L]['ex'])
        return out, base
    return make


@idea(42)
def i42():
    return dict(idea='entry 40 read on every row: the five-line state also fires on the row where ws60r turns to the far side of 50 (or ws60r\'s 2 h max turns over 77) while the state already holds, not only on a new-extremum row',
                lines=L5 + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='entry 40 condition; fires on rows where it holds AND (a new known extremum on the row OR it did not hold on the row before)',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision >= 0.93 AND median lead > entry 40 (359 / 360 min) on both tables',
                make=onset_make(L5, opp_side, w60_2h_over77),
                yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['precision'] for k in r) >= 0.93
                and r['1min']['median_lead_min'] > 359 and r['3min']['median_lead_min'] > 360)


# ---------------------------------------------------------------- 43
@idea(43)
def i43():
    L = ['ws15r', 'ws30r']
    return dict(idea='the ws15r + ws30r pair with the entry-40 ws60r reads: both troughs while ws60r is under 50 -> over77; both peaks while ws60r is over 50 AND ws60r was over 77 in the 2 hour lookback -> under23',
                lines=L + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where ws15r or ws30r gets a new known extremum: both troughs AND ws60r < 50 -> over77; both peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77 -> under23',
                yes_if=STD2 + '; base = every new extremum of the two lines (same kind, at level); ALSO precision >= 0.90 AND stable median lead > entry 40 (323 / 324 min) on both tables',
                make=combo_make(L, tcond=opp_side, pcond=w60_2h_over77),
                yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['precision'] for k in r) >= 0.90
                and r['1min']['stable_median_lead_min'] > 323 and r['3min']['stable_median_lead_min'] > 324)


# ---------------------------------------------------------------- 44
@idea(44)
def i44():
    L = ['ws3r', 'ws30r']
    return dict(idea='the ws3r + ws30r pair with the entry-40 ws60r reads: both troughs while ws60r is under 50 -> over77; both peaks while ws60r is over 50 AND ws60r was over 77 in the 2 hour lookback -> under23',
                lines=L + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where ws3r or ws30r gets a new known extremum: both troughs AND ws60r < 50 -> over77; both peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77 -> under23',
                yes_if=STD2 + '; base = every new extremum of the two lines (same kind, at level); ALSO precision >= 0.90 AND stable median lead > entry 43 (354 / 357 min) on both tables',
                make=combo_make(L, tcond=opp_side, pcond=w60_2h_over77),
                yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['precision'] for k in r) >= 0.90
                and r['1min']['stable_median_lead_min'] > 354 and r['3min']['stable_median_lead_min'] > 357)


# ---------------------------------------------------------------- 45
@idea(45)
def i45():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='ws3r + ws15r + ws30r with the entry-40 ws60r reads: all three troughs while ws60r is under 50 -> over77; all three peaks while ws60r is over 50 AND ws60r was over 77 in the 2 hour lookback -> under23',
                lines=L + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where one of the three gets a new known extremum: all three troughs AND ws60r < 50 -> over77; all three peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77 -> under23',
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= 0.92 AND stable median lead > entry 40 (323 / 324 min) on both tables',
                make=combo_make(L, tcond=opp_side, pcond=w60_2h_over77),
                yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['precision'] for k in r) >= 0.92
                and r['1min']['stable_median_lead_min'] > 323 and r['3min']['stable_median_lead_min'] > 324)


# ---------------------------------------------------------------- 46
def seglen_ge(d, S, line, rows):
    st = S[line]
    out = np.zeros(len(d['ws60r']), bool)
    for e in st['ex']:
        pass
    # per row: length of the 50-segment of the line's last known extremum
    seglen = np.zeros(len(d['ws60r']), int)
    ex = st['ex']
    for j, e in enumerate(ex):
        a = e['ki']
        b = ex[j + 1]['ki'] if j + 1 < len(ex) else len(seglen)
        seglen[a:b] = e['seg'][1] - e['seg'][0]
    return seglen >= rows


@idea(46)
def i46():
    def tc(d, S):
        return opp_side(d, S) & seglen_ge(d, S, 'ws30r', h2.LB[d['k']])

    def pc(d, S):
        return w60_2h_over77(d, S) & seglen_ge(d, S, 'ws30r', h2.LB[d['k']])
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='entry 45 plus x-axis length: ws30r\'s last extremum comes from a 50-segment at least 2 hours long (ws30r stayed under 50 for >= 2 h before the trough is known; over 50 for a peak)',
                lines=L + ['ws60r'], extremum_rule='seg (as entry 26), per line; segment length = rows from ws30r\'s cross under 50 to its cross back over 50 (peak mirrored)',
                condition='entry 45 condition AND ws30r\'s last known extremum segment length >= 2 h (120 rows 1min, 40 rows 3min)',
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision > entry 45 (0.931 / 0.933) AND events_predicted >= 14 on both tables',
                make=combo_make(L, tcond=tc, pcond=pc),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.931 and r['3min']['precision'] > 0.933
                and min(r[k]['events_predicted'] for k in r) >= 14)


# ---------------------------------------------------------------- 47
def armed(d):
    """per row, causal: over77 armed = ws60r has been under 50 at some row since its last cross over 77 (any cross,
    counted or not; True when no cross yet on the loaded rows); under23 armed = ws60r has been over 50 since its last
    cross under 23. This is the HIS 1129 50-crossed rule read forward: an armed kind is one whose next cross counts."""
    w = d['ws60r']
    n = len(w)
    a77 = np.zeros(n, bool); a23 = np.zeros(n, bool)
    s77, s23 = True, True
    for i in range(n):
        if i and w[i - 1] <= 77 < w[i]:
            s77 = False
        if i and w[i - 1] >= 23 > w[i]:
            s23 = False
        if w[i] < 50:
            s77 = True
        if w[i] > 50:
            s23 = True
        a77[i] = s77; a23[i] = s23
    return a77, a23


@idea(47)
def i47():
    L = ['ws3r', 'ws15r', 'ws30r']
    return dict(idea='ws3r + ws15r + ws30r state kept only for a kind whose next ws60r cross would count: over77 when ws60r has been under 50 since its last cross over 77; under23 when ws60r has been over 50 since its last cross under 23 (replaces the entry-45 ws60r reads)',
                lines=L + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where one of the three gets a new known extremum: all three troughs AND over77 armed -> over77; all three peaks AND under23 armed -> under23',
                yes_if=STD2 + '; base = every new extremum of the three lines (same kind, at level); ALSO precision >= 0.90 AND stable median lead > entry 45 (354 / 354 min) on both tables',
                make=combo_make(L, tcond=lambda d, S: armed(d)[0], pcond=lambda d, S: armed(d)[1]),
                yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['precision'] for k in r) >= 0.90
                and r['1min']['stable_median_lead_min'] > 354 and r['3min']['stable_median_lead_min'] > 354)


# ---------------------------------------------------------------- 48
@idea(48)
def i48():
    return dict(idea='the five-line state kept only for a kind whose next ws60r cross would count (entry 47 read on all five lines): all five troughs AND over77 armed -> over77; all five peaks AND under23 armed -> under23',
                lines=L5 + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where one of the five gets a new known extremum: all five troughs AND over77 armed -> over77; all five peaks AND under23 armed -> under23 (armed as entry 47)',
                yes_if=STD2 + '; base = every new extremum of the five lines (same kind, at level); ALSO precision >= 0.90, events_predicted >= 16 AND stable median lead >= 300 min on both tables',
                make=combo_make(L5, tcond=lambda d, S: armed(d)[0], pcond=lambda d, S: armed(d)[1]),
                yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['precision'] for k in r) >= 0.90
                and min(r[k]['events_predicted'] for k in r) >= 16 and min(r[k]['stable_median_lead_min'] for k in r) >= 300)


# ---------------------------------------------------------------- 49
@idea(49)
def i49():
    def make(d):
        ex = h2.extremums(d, 'ws30r', 'seg')
        a77, a23 = armed(d)
        c = lambda e: (e['kind'] == 'trough' and a77[e['ki']]) or (e['kind'] == 'peak' and a23[e['ki']])
        return preds_from(ex, c), preds_from(ex, lambda e: True)
    return dict(idea='ws30r alone with the armed read: a ws30r trough predicts over77 when ws60r has been under 50 since its last cross over 77; a ws30r peak predicts under23 when ws60r has been over 50 since its last cross under 23',
                lines=['ws30r', 'ws60r'], extremum_rule='seg (as entry 26) on ws30r',
                condition='at each ws30r known row: trough AND over77 armed -> over77; peak AND under23 armed -> under23 (armed as entry 47)',
                yes_if=STD2 + '; base = every ws30r extremum (same kind, at level); ALSO stable median lead > entry 44 (390 min) on both tables',
                make=make, yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['stable_median_lead_min'] or 0 for k in r) > 390)


# ---------------------------------------------------------------- 50
@idea(50)
def i50():
    L = ['ws5r', 'ws30r']
    return dict(idea='the ws5r + ws30r pair with the entry-40 ws60r reads: both troughs while ws60r is under 50 -> over77; both peaks while ws60r is over 50 AND ws60r was over 77 in the 2 hour lookback -> under23',
                lines=L + ['ws60r'], extremum_rule='seg (as entry 26), per line',
                condition='on a row where ws5r or ws30r gets a new known extremum: both troughs AND ws60r < 50 -> over77; both peaks AND ws60r > 50 AND max(ws60r over 2 h) > 77 -> under23',
                yes_if=STD2 + '; base = every new extremum of the two lines (same kind, at level); ALSO precision >= 0.90 AND stable median lead > entry 43 (354 / 357 min) on both tables',
                make=combo_make(L, tcond=opp_side, pcond=w60_2h_over77),
                yes_fn=lambda r, b: h2.std_yes(r, b) and min(r[k]['precision'] for k in r) >= 0.90
                and r['1min']['stable_median_lead_min'] > 354 and r['3min']['stable_median_lead_min'] > 357)


def short(tag, r, b):
    lv, lm = b['level_precision'], b['lvm'][0]
    return ('%s P %4d C %4d prec %5s | base %5s lvlK %5s lvlM %5s | ev %2d/17 lead %6s | first %d/%d | stable %6s | held %d | unres %d' % (
        tag, r['predictions'], r['correct'], r['precision'], b['precision'], None if lv is None else round(lv, 3),
        None if lm is None else round(lm, 3), r['events_predicted'], r['median_lead_min'], r['first_correct'],
        r['first_total'], r['stable_median_lead_min'], h2.held(r, b, r['_d']), r['unres']))


def main(n):
    spec = IDEAS[n]()
    entry, res, bases = h2.run_idea(n, spec['idea'], spec['lines'], spec['extremum_rule'], spec['condition'],
                                    spec['yes_if'], spec['make'], spec['yes_fn'], 'ideas2.py::i%02d' % n, show=False)
    for k in ('1min', '3min'):
        print(short(k[:2], res[k], bases[k]))
        print('     days', h2.perday(res[k]))
    done = {json.loads(l)['n'] for l in open(h2.DIR + 'ledger.jsonl')}
    print('RESULT', entry['result'])
    if len(sys.argv) > 2 and sys.argv[2] == 'bank':
        if n in done:
            print('already in ledger, not appended')
        else:
            entry['learned'] = sys.argv[3] if len(sys.argv) > 3 else ''
            h2.ledger_append(entry)
            print('appended', n)


if __name__ == '__main__':
    main(int(sys.argv[1]))

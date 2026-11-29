"""agent02 ideas, sitting 1. run: python3 ideas.py N  -> prints both tables, appends ledger entry N (once).
Every idea's yes_if is written in its block BEFORE it is run. Scoring: see h2.py docstring."""
import sys

import numpy as np

import h2

STD = ('on BOTH tables: precision >= base precision + 0.10, correct >= 8, days_held >= 5 of 7 '
       '(held = day precision > day base precision, or day precision 1.0)')
IDEAS = {}


def idea(n):
    def w(f):
        IDEAS[n] = f
        return f
    return w


def seg_base(line, rule='seg', k=None):
    def mk(d):
        ex = h2.extremums(d, line, rule, k)
        return ex
    return mk


# ---------------------------------------------------------------- 1
@idea(1)
def i01():
    def make(d):
        ex = h2.extremums(d, 'ws30r', 'seg')
        return (h2.ext_preds(ex, lambda e: (e['kind'] == 'trough' and e['val'] <= 23) or (e['kind'] == 'peak' and e['val'] >= 77)),
                h2.ext_preds(ex))
    return dict(idea='a ws30r trough that reached under 23 predicts over77; a ws30r peak that reached over 77 predicts under23',
                lines=['ws30r'],
                extremum_rule='seg: after a cross under 50 the trough is the min inside the below-50 segment, KNOWN at the row '
                              'ws30r crosses back over 50 (peak mirrored); one extremum per segment',
                condition='trough val <= 23 -> over77; peak val >= 77 -> under23; prediction at the known row, lasts until the next ws60r-to-oob',
                yes_if=STD, make=make, yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 2
def prev_cmp(ex):
    """attach 'pv' = val of the previous extremum of the same kind (None for the first)."""
    last = {}
    for e in ex:
        e['pv'] = last.get(e['kind'])
        last[e['kind']] = e['val']
    return ex


@idea(2)
def i02():
    def make(d):
        ex = prev_cmp(h2.extremums(d, 'ws30r', 'seg'))
        c = lambda e: e['pv'] is not None and ((e['kind'] == 'trough' and e['val'] > e['pv']) or (e['kind'] == 'peak' and e['val'] < e['pv']))
        return h2.ext_preds(ex, c), h2.ext_preds(ex)
    return dict(idea='a ws30r trough that is less deep than the previous ws30r trough predicts over77; a ws30r peak lower than the previous peak predicts under23',
                lines=['ws30r'], extremum_rule='seg (as entry 1)',
                condition='trough val > previous trough val -> over77; peak val < previous peak val -> under23',
                yes_if=STD, make=make, yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 3
def combo_make(lines, rule='seg', k=None, tcond=None, pcond=None):
    """fires on a row where any of `lines` has a NEW known extremum and the condition holds on every line's last known
    extremum. default condition: every line's last known extremum is a trough (-> over77) / a peak (-> under23).
    base: every new extremum of every line in `lines` (its own kind)."""
    def make(d):
        S = {L: h2.state(d, L, rule, k) for L in lines}
        new = np.zeros(len(d['ws60r']), bool)
        for L in lines:
            new |= S[L]['new']
        tm = np.all([S[L]['kind'] == -1 for L in lines], axis=0)
        pm = np.all([S[L]['kind'] == 1 for L in lines], axis=0)
        if tcond is not None:
            tm &= tcond(d, S)
        if pcond is not None:
            pm &= pcond(d, S)
        preds = h2.fire(d, tm, pm, new)
        base = []
        for L in lines:
            base += h2.ext_preds(S[L]['ex'])
        return preds, base
    return make


@idea(3)
def i03():
    L = ['ws10r', 'ws15r', 'ws30r']
    return dict(idea='when ws10r, ws15r and ws30r all have a trough as their last known extremum, predict over77 (all peaks -> under23)',
                lines=L, extremum_rule='seg (as entry 1), per line',
                condition='on a row where one of the three gets a new known extremum: all three last known extremums are troughs -> over77; all peaks -> under23',
                yes_if=STD + '; base = every new extremum of the three lines', make=combo_make(L), yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 4
@idea(4)
def i04():
    L = ['ws5r', 'ws10r', 'ws15r', 'ws30r']
    return dict(idea='entry 3 with ws5r added: ws5r, ws10r, ws15r and ws30r all have a trough as their last known extremum -> over77 (all peaks -> under23)',
                lines=L, extremum_rule='seg (as entry 1), per line',
                condition='on a row where one of the four gets a new known extremum: all four last known extremums are troughs -> over77; all peaks -> under23',
                yes_if=STD + '; base = every new extremum of the four lines', make=combo_make(L), yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 5
@idea(5)
def i05():
    L = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r']
    return dict(idea='all five lines (ws3r, ws5r, ws10r, ws15r, ws30r) have a trough as their last known extremum -> over77 (all peaks -> under23)',
                lines=L, extremum_rule='seg (as entry 1), per line',
                condition='on a row where one of the five gets a new known extremum: all five last known extremums are troughs -> over77; all peaks -> under23',
                yes_if=STD + '; base = every new extremum of the five lines', make=combo_make(L), yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 6
L5 = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r']


@idea(6)
def i06():
    tc = lambda d, S: np.all([S[L]['val'] <= 23 for L in L5], axis=0)
    pc = lambda d, S: np.all([S[L]['val'] >= 77 for L in L5], axis=0)
    return dict(idea='entry 5 plus depth: all five last troughs reached under 23 -> over77; all five last peaks reached over 77 -> under23',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='on a row where one of the five gets a new known extremum: all five last known extremums are troughs with val <= 23 -> over77; all peaks with val >= 77 -> under23',
                yes_if=STD + '; base = every new extremum of the five lines; ALSO precision above entry 5 (0.706 1min / 0.683 3min) on both tables',
                make=combo_make(L5, tcond=tc, pcond=pc),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.706 and r['3min']['precision'] > 0.683)


# ---------------------------------------------------------------- 7
def spread_rows(d, S, lines):
    xs = np.array([S[L]['xi'] for L in lines])
    return (xs.max(axis=0) - xs.min(axis=0)) * h2.STEP_MIN[d['k']]


@idea(7)
def i07():
    tc = lambda d, S: spread_rows(d, S, L5) <= 120
    return dict(idea='entry 5 plus x-axis position: the five last troughs (peaks) sit inside one 2 hour span of rows',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='all five last known extremums are troughs -> over77 (peaks -> under23), AND max(extremum row) - min(extremum row) over the five <= 120 min (the brief\'s 2 hour lookback)',
                yes_if=STD + '; base = every new extremum of the five lines; ALSO precision above entry 5 (0.706 1min / 0.683 3min) on both tables',
                make=combo_make(L5, tcond=tc, pcond=tc),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.706 and r['3min']['precision'] > 0.683)


# ---------------------------------------------------------------- 8
@idea(8)
def i08():
    return dict(idea='entry 5 with troughs/peaks known earlier: a trough is known when the line is 10 points above its running min since the cross under 50 (peak mirrored)',
                lines=L5, extremum_rule='rev k=10: after a cross under 50, running min m; trough KNOWN at the first row with line >= m + 10 inside the below-50 segment, else at the cross back over 50; trough = m (peak mirrored); one per segment',
                condition='on a row where one of the five gets a new known extremum: all five last known extremums are troughs -> over77; all peaks -> under23',
                yes_if=STD + '; base = every new extremum (rev k=10) of the five lines; ALSO median lead (1min) > entry 5 (188 min) on both tables',
                make=combo_make(L5, rule='rev', k=10),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['median_lead_min'] > 188 and r['3min']['median_lead_min'] > 178.5)


# ---------------------------------------------------------------- 9
def last_event_kind(d):
    """per row: kind of the last ws60r-to-oob at or before this row (+1 over77, -1 under23, 0 none yet), causal.
    events before the window are found the same way on the 2 h lookback rows."""
    w = d['ws60r']
    out = np.zeros(len(w), int)
    cur = 0
    for i in range(1, len(w)):
        if w[i - 1] <= 77 < w[i]:
            cur = 1
        elif w[i - 1] >= 23 > w[i]:
            cur = -1
        out[i] = cur
    return out


def swing_only(make):
    """keep only predictions OPPOSITE to the last ws60r-to-oob kind (over77 after an under23, under23 after an over77)."""
    def m(d):
        p, b = make(d)
        lk = last_event_kind(d)
        f = lambda ps: [(T, k) for T, k in ps if (k == 'over77' and lk[T] == -1) or (k == 'under23' and lk[T] == 1)]
        return f(p), f(b)
    return m


@idea(9)
def i09():
    return dict(idea='entry 5 scoped to the swing: only predictions opposite to the last ws60r-to-oob (over77 after an under23, under23 after an over77)',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='entry 5 condition AND the predicted kind differs from the kind of the last ws60r-to-oob at or before the row (reads ws60r event history, causal)',
                yes_if=STD + '; base = every new extremum of the five lines in the same swing scope',
                make=swing_only(combo_make(L5)), yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 10
def last_event_row(d):
    w = d['ws60r']
    out = np.full(len(w), -1)
    cur = -1
    for i in range(1, len(w)):
        if (w[i - 1] <= 77 < w[i]) or (w[i - 1] >= 23 > w[i]):
            cur = i
        out[i] = cur
    return out


@idea(10)
def i10():
    def fresh(d, S):
        er = last_event_row(d)
        return np.all([S[L]['xi'] > er for L in L5], axis=0)
    return dict(idea='entry 9 plus x-axis position: every one of the five last troughs (peaks) sits AFTER the row of the last ws60r-to-oob',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='entry 9 condition AND for all five lines extremum row > row of the last ws60r-to-oob (reads ws60r event history, causal)',
                yes_if=STD + '; base = scoped base of entry 9; ALSO first-per-interval correct share above entry 9 (15/24 1min, 15/22 3min) on both tables',
                make=swing_only(combo_make(L5, tcond=fresh, pcond=fresh)),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['first_correct'] / max(1, r['1min']['first_total']) > 15 / 24
                and r['3min']['first_correct'] / max(1, r['3min']['first_total']) > 15 / 22)


# ---------------------------------------------------------------- 11
def flip_only(make):
    """keep a prediction only when the previous kept-or-not prediction of the same idea was the OTHER kind (the first
    fire after the five-line state flips); the very first prediction is kept. reads only the idea's own predictions."""
    def m(d):
        p, b = make(d)
        out, last = [], None
        for T, k in p:
            if k != last:
                out.append((T, k))
            last = k
        return out, b
    return m


@idea(11)
def i11():
    return dict(idea='entry 5 read at its flips only: an all-five-trough prediction counts only when the previous all-five prediction was all-five-peak (and back); no ws60r read',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='entry 5 predictions, kept only when the kind differs from the previous entry-5 prediction (first fire after a flip)',
                yes_if=STD + '; base = every new extremum of the five lines (as entry 5); ALSO precision above entry 5 (0.706 1min / 0.683 3min) on both tables',
                make=flip_only(combo_make(L5)),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.706 and r['3min']['precision'] > 0.683)


# ---------------------------------------------------------------- 12
@idea(12)
def i12():
    tc = lambda d, S: S['ws30r']['val'] <= 23
    pc = lambda d, S: S['ws30r']['val'] >= 77
    return dict(idea='entry 11 (flip of the five-line state) plus depth of the slowest line: ws30r last trough reached under 23 (peak over 77)',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='all five last known extremums are troughs AND ws30r last trough val <= 23 -> over77 (mirrored peaks >= 77 -> under23), kept at the flip only (as entry 11)',
                yes_if=STD + '; base = every new extremum of the five lines; ALSO precision above entry 11 (0.600) on both tables',
                make=flip_only(combo_make(L5, tcond=tc, pcond=pc)),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.6 and r['3min']['precision'] > 0.6)


# ---------------------------------------------------------------- 13
@idea(13)
def i13():
    L = ['ws10r', 'ws15r', 'ws30r']
    return dict(idea='entry 9 swing scope with the three slow lines only: ws10r, ws15r, ws30r all last troughs -> over77 (peaks -> under23), opposite to the last ws60r-to-oob',
                lines=L, extremum_rule='seg (as entry 1), per line',
                condition='entry 3 condition AND the predicted kind differs from the last ws60r-to-oob kind (reads ws60r event history, causal)',
                yes_if=STD + '; base = every new extremum of the three lines in the swing scope; ALSO median lead (1min and 3min) above entry 9 (258 / 261 min)',
                make=swing_only(combo_make(L)),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['median_lead_min'] > 258 and r['3min']['median_lead_min'] > 261)


# ---------------------------------------------------------------- 14
@idea(14)
def i14():
    return dict(idea='entry 9 with the 2 hour lookback extremum rule (lbx) instead of seg',
                lines=L5, extremum_rule='lbx: at the row the line crosses back over 50 (under 50 for a peak), trough = min over the 2 h lookback rows (known-120 min .. known); a trough on the same row as the previous trough is not new and is dropped (peak mirrored)',
                condition='on a row where one of the five gets a new known extremum: all five last known extremums are troughs -> over77 (peaks -> under23), AND opposite to the last ws60r-to-oob kind',
                yes_if=STD + '; base = every new lbx extremum of the five lines in the swing scope; ALSO precision above entry 9 (0.773 / 0.804) on both tables',
                make=swing_only(combo_make(L5, rule='lbx')),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.773 and r['3min']['precision'] > 0.804)


# ---------------------------------------------------------------- 15
@idea(15)
def i15():
    tc = lambda d, S: (S['ws30r']['val'] >= S['ws15r']['val']) & (S['ws15r']['val'] >= S['ws10r']['val'])
    pc = lambda d, S: (S['ws30r']['val'] <= S['ws15r']['val']) & (S['ws15r']['val'] <= S['ws10r']['val'])
    return dict(idea='entry 5 plus depth across lines: the slower the line, the less deep its last trough (ws30r >= ws15r >= ws10r trough val); peaks mirrored',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='all five last known extremums are troughs AND trough val ws30r >= ws15r >= ws10r -> over77; all peaks AND peak val ws30r <= ws15r <= ws10r -> under23; no ws60r read',
                yes_if=STD + '; base = every new extremum of the five lines; ALSO precision above entry 5 (0.706 / 0.683) on both tables',
                make=combo_make(L5, tcond=tc, pcond=pc),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.706 and r['3min']['precision'] > 0.683)


# ---------------------------------------------------------------- 16
@idea(16)
def i16():
    L = ['ws5r', 'ws10r', 'ws15r', 'ws30r']
    return dict(idea='entry 9 without ws3r: ws5r, ws10r, ws15r, ws30r all last troughs -> over77 (peaks -> under23), opposite to the last ws60r-to-oob',
                lines=L, extremum_rule='seg (as entry 1), per line',
                condition='entry 4 condition AND the predicted kind differs from the last ws60r-to-oob kind (reads ws60r event history, causal)',
                yes_if=STD + '; base = every new extremum of the four lines in the swing scope; ALSO precision >= entry 9 (0.773 / 0.804) on both tables',
                make=swing_only(combo_make(L)),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] >= 0.773 and r['3min']['precision'] >= 0.804)


# ---------------------------------------------------------------- 17
@idea(17)
def i17():
    L = ['ws3r', 'ws30r']
    return dict(idea='swing scope with the fastest and the slowest line only: ws3r and ws30r both last troughs -> over77 (peaks -> under23), opposite to the last ws60r-to-oob',
                lines=L, extremum_rule='seg (as entry 1), per line',
                condition='on a row where ws3r or ws30r gets a new known extremum: both last known extremums are troughs -> over77; both peaks -> under23; AND the predicted kind differs from the last ws60r-to-oob kind',
                yes_if=STD + '; base = every new extremum of the two lines in the swing scope',
                make=swing_only(combo_make(L)), yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 18
@idea(18)
def i18():
    L = ['ws3r']
    return dict(idea='single line in swing scope: a new ws3r trough -> over77 (peak -> under23), only when opposite to the last ws60r-to-oob',
                lines=L, extremum_rule='seg (as entry 1)',
                condition='every new ws3r extremum, kept when its predicted kind differs from the last ws60r-to-oob kind',
                yes_if=STD + '; base = every new extremum of the FIVE lines in the swing scope (entry 9 base: 0.594 / 0.647)',
                make=lambda d: (swing_only(combo_make(L))(d)[0], swing_only(combo_make(L5))(d)[1]), yes_fn=h2.std_yes)


# ---------------------------------------------------------------- 19
def minute_of_hour(d):
    return np.array([int(t[14:16]) for t in d['ts_utc']])


@idea(19)
def i19():
    hr = lambda d, S: minute_of_hour(d) == 0
    return dict(idea='entry 5 read on hour rows only: the all-five fire counts only when its row is at minute 00 (lines move ~7 points at :00 vs 0.5-3.9 on other rows)',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='entry 5 condition AND the fire row ts_utc minute == 00; no ws60r read',
                yes_if=STD + '; base = every new extremum of the five lines; ALSO precision above entry 5 (0.706 / 0.683) on both tables',
                make=combo_make(L5, tcond=hr, pcond=hr),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.706 and r['3min']['precision'] > 0.683)


# ---------------------------------------------------------------- 20
def second_fire(make):
    """keep a prediction only when the same idea already fired the same kind at an earlier row since the last
    ws60r-to-oob (the 2nd, 3rd, ... fire after the last event)."""
    def m(d):
        p, b = make(d)
        er = last_event_row(d)
        out, cnt = [], {}
        for T, k in p:
            key = (int(er[T]), k)
            cnt[key] = cnt.get(key, 0) + 1
            if cnt[key] >= 2:
                out.append((T, k))
        return out, b
    return m


@idea(20)
def i20():
    return dict(idea='entry 9 read from its 2nd fire: a swing-scope all-five prediction counts only when the all-five state already fired the same kind once since the last ws60r-to-oob',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='entry 9 predictions, kept from the 2nd same-kind fire after the last ws60r-to-oob (reads ws60r event history, causal)',
                yes_if=STD + '; base = entry 9 scoped base; ALSO first-per-interval correct share above entry 9 (15/24 1min, 15/22 3min) AND >= 12 run-first events predicted, on both tables',
                make=second_fire(swing_only(combo_make(L5))),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['first_correct'] / max(1, r['1min']['first_total']) > 15 / 24
                and r['3min']['first_correct'] / max(1, r['3min']['first_total']) > 15 / 22 and r['1min']['run_pred'] >= 12 and r['3min']['run_pred'] >= 12)


# ---------------------------------------------------------------- 21
@idea(21)
def i21():
    L = ['ws3r', 'ws30r']
    return dict(idea='entry 17 (ws3r + ws30r pair, swing scope) read from its 2nd fire since the last ws60r-to-oob',
                lines=L, extremum_rule='seg (as entry 1), per line',
                condition='entry 17 predictions, kept from the 2nd same-kind fire after the last ws60r-to-oob (reads ws60r event history, causal)',
                yes_if=STD + '; base = entry 17 scoped base; ALSO precision >= 0.80 and median lead > entry 20 (163 / 162 min) on both tables',
                make=second_fire(swing_only(combo_make(L))),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] >= 0.8 and r['3min']['precision'] >= 0.8
                and r['1min']['median_lead_min'] > 163 and r['3min']['median_lead_min'] > 162)


# ---------------------------------------------------------------- 22
def lb_minmax(d, line):
    """per row: min and max of `line` over the 2 hour lookback (rows T-LB .. T), causal."""
    x = d[line]
    n, lb = len(x), h2.LB[d['k']]
    mn = np.array([x[max(0, i - lb):i + 1].min() for i in range(n)])
    mx = np.array([x[max(0, i - lb):i + 1].max() for i in range(n)])
    return mn, mx


@idea(22)
def i22():
    def tc(d, S):
        return np.all([lb_minmax(d, L)[0] <= 23 for L in L5], axis=0)

    def pc(d, S):
        return np.all([lb_minmax(d, L)[1] >= 77 for L in L5], axis=0)
    return dict(idea='entry 9 plus 2 hour depth: at the fire row every one of the five lines has been under 23 (for a trough fire; over 77 for a peak fire) inside the 2 hour lookback',
                lines=L5, extremum_rule='seg (as entry 1), per line; depth read as the min/max of each line over rows T-120 min .. T',
                condition='entry 9 condition AND for all five lines min over the 2 h lookback <= 23 (over77 fires) / max >= 77 (under23 fires)',
                yes_if=STD + '; base = entry 9 scoped base; ALSO precision above entry 9 (0.773 / 0.804) AND >= 10 run-first events predicted on both tables',
                make=swing_only(combo_make(L5, tcond=tc, pcond=pc)),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.773 and r['3min']['precision'] > 0.804
                and r['1min']['run_pred'] >= 10 and r['3min']['run_pred'] >= 10)


# ---------------------------------------------------------------- 23
def completer_make(lines, who, rule='seg'):
    """entry-5 style fire, kept only when a line in `who` is one that got its new extremum on the fire row."""
    def make(d):
        S = {L: h2.state(d, L, rule) for L in lines}
        new_who = np.zeros(len(d['ws60r']), bool)
        for L in who:
            new_who |= S[L]['new']
        tm = np.all([S[L]['kind'] == -1 for L in lines], axis=0)
        pm = np.all([S[L]['kind'] == 1 for L in lines], axis=0)
        base = []
        for L in lines:
            base += h2.ext_preds(S[L]['ex'])
        return h2.fire(d, tm, pm, new_who), base
    return make


@idea(23)
def i23():
    return dict(idea='entry 5 fires completed by a fast line: the all-five state counts when the line that just got its new trough (peak) is ws3r or ws5r, i.e. the fast lines re-join slower lines already past 50',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='all five last known extremums are troughs -> over77 (peaks -> under23), on a row where ws3r or ws5r gets a new known extremum; no ws60r read',
                yes_if=STD + '; base = every new extremum of the five lines; ALSO precision above entry 5 (0.706 / 0.683) on both tables',
                make=completer_make(L5, ['ws3r', 'ws5r']),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.706 and r['3min']['precision'] > 0.683)


# ---------------------------------------------------------------- 24
@idea(24)
def i24():
    return dict(idea='entry 23 in the swing scope: all-five fires completed by ws3r or ws5r, kept when opposite to the last ws60r-to-oob',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='entry 23 condition AND the predicted kind differs from the last ws60r-to-oob kind (reads ws60r event history, causal)',
                yes_if=STD + '; base = entry 9 scoped base; ALSO precision above entry 9 (0.773 / 0.804) AND median lead above entry 20 (163 / 162 min) on both tables',
                make=swing_only(completer_make(L5, ['ws3r', 'ws5r'])),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.773 and r['3min']['precision'] > 0.804
                and r['1min']['median_lead_min'] > 163 and r['3min']['median_lead_min'] > 162)


# ---------------------------------------------------------------- 25
@idea(25)
def i25():
    return dict(idea='entry 24 with ws3r as the only completer: all-five fires on a row where ws3r gets its new trough (peak), opposite to the last ws60r-to-oob',
                lines=L5, extremum_rule='seg (as entry 1), per line',
                condition='all five last known extremums are troughs -> over77 (peaks -> under23), on a row where ws3r gets a new known extremum, AND opposite to the last ws60r-to-oob kind',
                yes_if=STD + '; base = entry 9 scoped base; ALSO precision above entry 24 (0.837 / 0.886) AND >= 12 run-first events predicted on both tables',
                make=swing_only(completer_make(L5, ['ws3r'])),
                yes_fn=lambda r, b: h2.std_yes(r, b) and r['1min']['precision'] > 0.837 and r['3min']['precision'] > 0.886
                and r['1min']['run_pred'] >= 12 and r['3min']['run_pred'] >= 12)


def main(n):
    if n not in IDEAS:
        raise SystemExit('no idea %d' % n)
    spec = IDEAS[n]()
    entry, res, bases = h2.run_idea(n, spec['idea'], spec['lines'], spec['extremum_rule'], spec['condition'],
                                    spec['yes_if'], spec['make'], spec['yes_fn'], 'ideas.py::i%02d' % n)
    done = set()
    try:
        import json
        done = {json.loads(l)['n'] for l in open(h2.DIR + 'ledger.jsonl')}
    except FileNotFoundError:
        pass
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

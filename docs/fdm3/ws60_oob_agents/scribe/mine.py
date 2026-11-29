"""scribe: my own builds of every member of the voted top 5, written from the rule text in the candidate list, plus my
own scorer. Reads the six lines through data.py only (dl.load caches D.load to a pickle in this folder).

A call is (row, kind): row = the row where it is KNOWN, kind 'over77' (from a trough) or 'under23' (from a peak).
"""
import numpy as np

import dl
import data as D

O, U = 'over77', 'under23'
LB = {'1min': 120, '3min': 40}
STEP = {'1min': 1, '3min': 3}
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')
_T = {}


def get(k):
    if k in _T:
        return _T[k]
    d = dl.load(k)
    d['k'] = k; d['lb'] = LB[k]; d['step'] = STEP[k]; d['n'] = len(d['ws60r'])
    ev = D.events(d)
    d['ev_i'] = np.array([e['i'] for e in ev], int)
    d['ev_k'] = np.array([e['kind'] for e in ev])
    _T[k] = d
    return d


# ------------------------------------------------------------------ crosses and extrema
def crosses(x):
    """every cross of 50, in order: (row, +1 cross over 50 | -1 cross under 50). No value sits on 50.0 exactly."""
    ab = x > 50
    idx = np.flatnonzero(ab[1:] != ab[:-1]) + 1
    return [(int(i), 1 if ab[i] else -1) for i in idx]


def ex_cross(d, line):
    """a line that crossed under 50 finds a trough, KNOWN at its cross back over 50 (and the mirror). Known rows and
    kinds only (the value is not read by any top-5 member's fence / band / trigger part)."""
    cr = crosses(d[line])
    return [(b, 'trough' if s == 1 else 'peak') for (b, s) in cr[1:]]


def ex_turn(d, line, dp=10.0):
    """turn rule: a stretch below 50 runs from a cross under 50 (row a) to the next cross over 50 (row b); its trough
    is KNOWN at the first row t >= a where the line is dp points or more above its running min since a, or at b if
    that comes first. Mirror for a peak. An open last stretch with no such row gives nothing."""
    x = d[line]; n = len(x)
    cr = crosses(x)
    out = []
    for j, (a, s) in enumerate(cr):
        b = cr[j + 1][0] if j + 1 < len(cr) else n
        seg = x[a:b]
        if s == -1:
            hit = np.flatnonzero(seg - np.minimum.accumulate(seg) >= dp)
        else:
            hit = np.flatnonzero(np.maximum.accumulate(seg) - seg >= dp)
        if len(hit):
            t = a + int(hit[0])
        elif b < n:
            t = b
        else:
            continue
        out.append((t, 'trough' if s == -1 else 'peak'))
    return out


def ex_ruleA(d, line):
    """C16 Rule A: at each cross over 50 (row T) the trough is the line's lowest row over [T-2h, T], known at T; at
    each cross under 50 the peak is the highest row over [T-2h, T]; a trough (peak) on the same row as the last
    trough (peak) found is skipped."""
    x = d[line]; lb = d['lb']
    last = {'trough': None, 'peak': None}
    out = []
    for T, s in crosses(x):
        lo = max(T - lb, 0)
        if s == 1:
            r = lo + int(np.argmin(x[lo:T + 1])); kd = 'trough'
        else:
            r = lo + int(np.argmax(x[lo:T + 1])); kd = 'peak'
        if last[kd] == r:
            continue
        last[kd] = r
        out.append((T, kd))
    return out


def call(kd):
    return O if kd == 'trough' else U


def fence(d, ex):
    """a trough known while ws60r < 23 calls over77; a peak known while ws60r > 77 calls under23."""
    w = d['ws60r']
    return {(t, call(kd)) for t, kd in ex if (kd == 'trough' and w[t] < 23) or (kd == 'peak' and w[t] > 77)}


# ------------------------------------------------------------------ per-row reads
def seam_step(d, line, tf):
    """per row: x[s] - x[s-1], s = the latest row at or before it holding a seam of that TF; nan before the first."""
    s = D.seam_in_row(d, tf); x = d[line]
    out = np.full(d['n'], np.nan); cur = np.nan
    for t in range(d['n']):
        if s[t] and t > 0:
            cur = x[t] - x[t - 1]
        out[t] = cur
    return out


def run_median_abs_step(d, line, tf):
    """per row t: the median |x[s] - x[s-1]| over every seam row s <= t of that TF, from the table's first row."""
    s = D.seam_in_row(d, tf); x = d[line]
    out = np.full(d['n'], np.nan); vals = []
    for t in range(d['n']):
        if s[t] and t > 0:
            vals.append(abs(x[t] - x[t - 1]))
        if vals:
            out[t] = float(np.median(vals))
    return out


def last_cross(d, line):
    """per row: (row of the line's latest cross of 50 at or before it, its direction); -1 / 0 before the first."""
    R = np.full(d['n'], -1, int); S = np.zeros(d['n'], int)
    for r, s in crosses(d[line]):
        R[r:] = r; S[r:] = s
    return R, S


def last_ex_kind(d, ex):
    """per row: kind of the latest extremum KNOWN at or before it ('' before the first)."""
    K = np.full(d['n'], '', dtype=object)
    for t, kd in sorted(ex):
        K[t:] = kd
    return K


def armed(d, row, kind):
    """over77 armed: ws60r under 50 at some row since its last cross over 77 (every cross; row 0 when none);
    under23 armed: ws60r over 50 at some row since its last cross under 23."""
    w = d['ws60r']
    if kind == O:
        c = np.flatnonzero((w[:-1] <= 77) & (w[1:] > 77)) + 1
    else:
        c = np.flatnonzero((w[:-1] >= 23) & (w[1:] < 23)) + 1
    p = c[c <= row]
    a = int(p[-1]) if len(p) else 0
    seg = w[a:row + 1]
    return bool((seg < 50).any()) if kind == O else bool((seg > 50).any())


# ------------------------------------------------------------------ members
def m_turn(d, lines):
    return set().union(*[fence(d, ex_turn(d, L)) for L in lines])


def m_C16(d, lines=('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')):
    return set().union(*[fence(d, ex_ruleA(d, L)) for L in lines])


def band(d):
    """C1's band part: a ws3r trough while the last extrema known for ws10r, ws15r and ws30r at or before T are all
    troughs AND ws60r's last 60-min seam jump > 0 calls over77; peaks with a jump < 0 call under23."""
    j = seam_step(d, 'ws60r', 60)
    K = {L: last_ex_kind(d, ex_cross(d, L)) for L in ('ws10r', 'ws15r', 'ws30r')}
    out = set()
    for t, kd in ex_cross(d, 'ws3r'):
        if all(K[L][t] == kd for L in K):
            if (kd == 'trough' and j[t] > 0) or (kd == 'peak' and j[t] < 0):
                out.add((t, call(kd)))
    return out


def m_C1(d):
    P = fence(d, ex_cross(d, 'ws3r')) | band(d)
    return {p for p in P if armed(d, *p)}


def m_C52(d):
    P = set().union(*[fence(d, ex_cross(d, L)) for L in ('ws3r', 'ws10r', 'ws15r', 'ws30r')]) | band(d)
    return {p for p in P if armed(d, *p)}


def m_C41c(d):
    """C41 (agent09 entry 100) with both seam-step thresholds as the running median at or before k."""
    step = d['step']
    c30, s30 = last_cross(d, 'ws30r')
    c10, s10 = last_cross(d, 'ws10r')
    x30 = d['ws30r']; lb = d['lb']
    J30, J15 = seam_step(d, 'ws30r', 30), seam_step(d, 'ws15r', 15)
    M30, M15 = run_median_abs_step(d, 'ws30r', 30), run_median_abs_step(d, 'ws15r', 15)
    K10 = last_ex_kind(d, ex_cross(d, 'ws10r'))
    K15 = last_ex_kind(d, ex_cross(d, 'ws15r'))
    ex10 = set(ex_cross(d, 'ws10r')); ex3 = set(ex_cross(d, 'ws3r'))
    rows = sorted({t for t, _ in ex10 | ex3})
    out = set()
    for k in rows:
        for kd in ('trough', 'peak'):
            if not ((k, kd) in ex10 or ((k, kd) in ex3 and K10[k] == kd)):
                continue
            c = c30[k]
            if c < 0:
                continue
            age = (k - c) * step
            if not (30 < age <= 240):
                continue
            lo = max(c - lb, 0)
            if kd == 'trough':
                if not (x30[k] > 50 and x30[lo:c + 1].min() <= 35):
                    continue
                if not (J30[k] >= -M30[k] and J15[k] >= -M15[k]):
                    continue
            else:
                if not (x30[k] < 50 and x30[lo:c + 1].max() >= 65):
                    continue
                if not (J30[k] <= M30[k] and J15[k] <= M15[k]):
                    continue
                if K15[k] != 'peak':
                    continue
                if (k, kd) not in ex10 and (k - c10[k]) * step > 120:
                    continue
            out.add((k, call(kd)))
    return out


def m_i57(d, lines=('ws3r', 'ws5r', 'ws10r')):
    """C47 part 2: a cross-rule trough known while 50 < ws60r <= 77, ws60r under 50 at some row since its last cross
    over 77, and ws60r's step on its latest 60-min seam row > 0 -> over77; mirror -> under23."""
    w = d['ws60r']; st = seam_step(d, 'ws60r', 60)
    out = set()
    for L in lines:
        for t, kd in ex_cross(d, L):
            if kd == 'trough' and 50 < w[t] <= 77 and st[t] > 0 and armed(d, t, O):
                out.add((t, O))
            if kd == 'peak' and 23 <= w[t] < 50 and st[t] < 0 and armed(d, t, U):
                out.add((t, U))
    return out


def m_C47(d):
    return m_turn(d, ('ws3r', 'ws5r', 'ws10r')) | m_i57(d)


def m_C56(d):
    w = d['ws60r']; st = seam_step(d, 'ws60r', 60); M = run_median_abs_step(d, 'ws60r', 60)
    out = set()
    for t, kd in ex_cross(d, 'ws3r'):
        if kd == 'trough':
            if w[t] < 23 or (23 <= w[t] <= 77 and st[t] >= M[t] and armed(d, t, O)):
                out.add((t, O))
        else:
            if w[t] > 77 or (23 <= w[t] <= 77 and st[t] <= -M[t] and armed(d, t, U)):
                out.add((t, U))
    return out


def m_C12(d, hold='script'):
    """agent03 idea 99 (standard reading), my reading of the rule text:
    trough at T (ws3r cross-rule) calls over77 when any arm holds:
      arm 1: ws60r[T] < 23
      arm 2: 23 <= ws60r[T] <= 77, ws30r[T] > 77, and this ws30r > 77 stretch is the first one that starts after
             ws60r's last cross under 50
      arm 3: 50 < ws60r[T] <= 77; ws15r[T] > 77 and T is inside ws15r's first > 77 episode since ws60r's last cross
             over 50 (episode = from ws15r's first cross over 77 after that cross until its next cross under 50); ws60r
             not > 77 at any row since that cross
      arm 59: 50 < ws60r[T] <= 77; ws60r not > 77 at any row since its last cross over 50; T at least 10 min after the
             first 60-min seam row at or after that cross
    peaks mirror it and call under23."""
    w = d['ws60r']; x30 = d['ws30r']; x15 = d['ws15r']; step = d['step']
    c60, s60 = last_cross(d, 'ws60r')
    cr60 = crosses(w)
    seam = D.seam_in_row(d, 60)
    # the seam hold: 'at least 10 min after the first 60-min seam row'. 'script' = agent03's int(10 // step) rows (10 on
    # 1min, 3 rows = 9 min on 3min); 'literal' = the first row 10 min or more after it (10 on 1min, 4 rows = 12 min on 3min)
    hold_rows = int(10 // step) if hold == 'script' else int(np.ceil(10 / step))
    out = set()

    def last_cross_dir(T, sdir):
        p = [r for r, s in cr60 if s == sdir and r <= T]
        return p[-1] if p else -1

    def first_stretch_since(x, c, T, hi):
        """x beyond hi (> hi if hi > 50 else < hi) at T, in the first such stretch that starts after row c."""
        beyond = (x > hi) if hi > 50 else (x < hi)
        if not beyond[T] or c < 0:
            return False
        a = T
        while a > 0 and beyond[a - 1]:
            a -= 1
        if a <= c:                      # the stretch started at or before the cross
            return False
        return not beyond[c + 1:a].any() if a > c + 1 else True

    def first_episode_since(x, c, T, hi):
        """x inside its first out-of-fence episode (from the cross out of 77 / 23 until the cross back over / under
        50) that starts after row c."""
        out_ = (x > hi) if hi > 50 else (x < hi)
        if c < 0 or not out_[T]:            # 'ws15r is > 77 (< 23)' at T
            return False
        back = (x < 50) if hi > 50 else (x > 50)
        st = None
        for r in range(c + 1, T + 1):
            if st is None:
                if out_[r] and not out_[r - 1]:     # the episode starts at a cross out of 77 / 23
                    st = r
            else:
                if back[r]:
                    return False              # the first episode ended before T
        return st is not None

    for T, kd in ex_cross(d, 'ws3r'):
        if not d['in_window'][T]:
            continue
        v = w[T]
        if kd == 'trough':
            ok = v < 23
            if not ok and 23 <= v <= 77:
                ok = first_stretch_since(x30, last_cross_dir(T, -1), T, 77)
            if not ok and 50 < v <= 77:
                c = last_cross_dir(T, 1)
                quiet = c >= 0 and not (w[c:T + 1] > 77).any()
                if quiet and first_episode_since(x15, c, T, 77):
                    ok = True
                if not ok and quiet:
                    s0 = next((r for r in range(c, T + 1) if seam[r]), None)
                    ok = s0 is not None and T - s0 >= hold_rows
            if ok:
                out.add((T, O))
        else:
            ok = v > 77
            if not ok and 23 <= v <= 77:
                ok = first_stretch_since(x30, last_cross_dir(T, 1), T, 23)
            if not ok and 23 <= v < 50:
                c = last_cross_dir(T, -1)
                quiet = c >= 0 and not (w[c:T + 1] < 23).any()
                if quiet and first_episode_since(x15, c, T, 23):
                    ok = True
                if not ok and quiet:
                    s0 = next((r for r in range(c, T + 1) if seam[r]), None)
                    ok = s0 is not None and T - s0 >= hold_rows
            if ok:
                out.add((T, U))
    return out


CANDS = {
    'C78': lambda d: m_C1(d) | m_C16(d) | m_C41c(d) | m_turn(d, ('ws3r', 'ws5r', 'ws10r')),
    'C79': lambda d: m_C52(d) | m_C41c(d) | m_turn(d, ('ws3r', 'ws10r', 'ws15r', 'ws30r')),
    'C47': m_C47,
    'C81': lambda d: m_C56(d) | m_turn(d, ('ws3r',)),
    'C82': lambda d: m_C12(d) | m_turn(d, ('ws3r', 'ws15r', 'ws30r')),
}


def _ex_calls(ex):
    return {(t, call(kd)) for t, kd in ex}


BASES = {   # every extremum of the members' own rules on their trigger lines, with no condition
    'C78': lambda d: set().union(_ex_calls(ex_cross(d, 'ws3r')), *[_ex_calls(ex_ruleA(d, L)) for L in
                                 ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')], _ex_calls(ex_cross(d, 'ws10r')),
                                 *[_ex_calls(ex_turn(d, L)) for L in ('ws3r', 'ws5r', 'ws10r')]),
    'C79': lambda d: set().union(*[_ex_calls(ex_cross(d, L)) | _ex_calls(ex_turn(d, L)) for L in
                                   ('ws3r', 'ws10r', 'ws15r', 'ws30r')]),
    'C47': lambda d: set().union(*[_ex_calls(ex_cross(d, L)) | _ex_calls(ex_turn(d, L)) for L in
                                   ('ws3r', 'ws5r', 'ws10r')]),
    'C81': lambda d: _ex_calls(ex_cross(d, 'ws3r')) | _ex_calls(ex_turn(d, 'ws3r')),
    'C82': lambda d: _ex_calls(ex_cross(d, 'ws3r')) | set().union(*[_ex_calls(ex_turn(d, L)) for L in
                                                                    ('ws3r', 'ws15r', 'ws30r')]),
}


# ------------------------------------------------------------------ scorer
def score(d, P):
    """the next ws60r-to-oob = the first event at a row > the call's row; correct when it is the called kind; a call
    with no event after it is pending and not counted. lead = event row - call row, in minutes."""
    P = sorted({(int(r), k) for r, k in P if d['in_window'][int(r)]})
    ev_i, ev_k, step = d['ev_i'], d['ev_k'], d['step']
    rows, ok, tgt, lead, pend = [], [], [], [], 0
    for r, k in P:
        j = int(np.searchsorted(ev_i, r, side='right'))
        if j >= len(ev_i):
            pend += 1
            continue
        rows.append(r); ok.append(ev_k[j] == k); tgt.append(j); lead.append((ev_i[j] - r) * step)
    rows, ok, tgt, lead = np.array(rows, int), np.array(ok, bool), np.array(tgt, int), np.array(lead, float)
    first = {}
    for j in range(len(ev_i)):
        m = ok & (tgt == j)
        if m.any():
            first[j] = float(lead[m].max())
    wrong_gaps = sorted(set(tgt[~ok].tolist()))
    per_day = {day: [int(ok[d['date'][rows] == day].sum()), int((d['date'][rows] == day).sum())] for day in DAYS}
    return {'P': len(rows), 'C': int(ok.sum()), 'pending': pend, 'ev': len(first), 'events': len(ev_i),
            'median_lead': float(np.median(list(first.values()))) if first else -1,
            'lead17': float(sum(first.values()) / len(ev_i)), 'first': first, 'wrong_gaps': wrong_gaps,
            'per_day': per_day, '_rows': rows, '_ok': ok}


def base_rate(d, B, S):
    """D.base_at_level on the base rows (kinds pooled), weighted by the idea's rows at ws60r level; overall and per
    day (a day with no base row at a level the idea uses takes the overall rate at that level)."""
    rate, per = D.base_at_level(d, B['_rows'], B['_ok'], S['_rows'])
    lvl_rate = {L: (per[L][0] / per[L][1] if per[L][1] else np.nan) for L in (1, 0)}
    bl = D.level(d, B['_rows']) if len(B['_rows']) else np.array([], int)
    il = D.level(d, S['_rows']) if len(S['_rows']) else np.array([], int)
    bd, idd = d['date'][B['_rows']], d['date'][S['_rows']]
    pdays, held = {}, 0
    for day in DAYS:
        mi = idd == day
        if not mi.any():
            pdays[day] = None
            continue
        tot = 0.0
        for L in (1, 0):
            ni = int((mi & (il == L)).sum())
            if ni:
                mb = (bd == day) & (bl == L)
                tot += ni * (B['_ok'][mb].mean() if mb.any() else lvl_rate[L])
        pdays[day] = tot / int(mi.sum())
        c, p = S['per_day'][day]
        if p and c / p >= pdays[day]:
            held += 1
    return float(rate), per, pdays, held


def base_rate_kind(d, B, S):
    """the same, with the base split per (extremum kind, ws60r level) cell instead of pooled over kinds."""
    br, ir = B['_rows'], S['_rows']
    return float(rate_cells(d, br, B['_ok'], B.get('_k'), ir, S.get('_k')))


def rate_cells(d, br, bok, bk, ir, ik):
    bl, il = D.level(d, br), D.level(d, ir)
    tot = 0.0
    for kk in (O, U):
        for L in (1, 0):
            ni = int(((ik == kk) & (il == L)).sum())
            if ni:
                m = (bk == kk) & (bl == L)
                tot += ni * bok[m].mean()
    return tot / len(ir)

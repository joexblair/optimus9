"""Sitting-3 conditions (all causal: read rows at or before the known row T).

The seam jump (HIS 1129, BRIEF READ FIRST item 4): a line's own TF bar seam on the midnight grid. For a seam, r0 = the
first row whose read is after the seam (D.seam_in_row), rK = the last row of the same bar whose read is at most `mins`
minutes after the seam (D.minutes_since_seam). The post-jump direction = sign(x[rK] - x[r0]) (the move after the jump),
known at rK. The jump = x[r0] - x[r0 - 1]."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import numpy as np
import helper as H
import data as D
import cond2 as C2
import cond21 as C
TF = {'ws3r': 3, 'ws5r': 5, 'ws10r': 10, 'ws15r': 15, 'ws30r': 30, 'ws60r': 60}
_PJ = {}


def post_jump(w, L, mins=10):
    """per-seam list [(r0, rK, dir, jump)] and per-row arrays: pdir[t] = dir of the last window with rK <= t, pk[t] = its rK."""
    key = (w, L, mins)
    if key not in _PJ:
        d, _ = H.get(w); x = d[L]; n = len(x)
        s = D.seam_in_row(d, TF[L]); m = D.minutes_since_seam(d, TF[L])
        seams = np.flatnonzero(s)
        lst = []
        for r0 in seams:
            r = r0
            while r + 1 < n and not s[r + 1] and m[r + 1] <= mins:
                r += 1
            if r == r0 or m[r] > mins:
                continue
            lst.append((int(r0), int(r), int(np.sign(x[r] - x[r0])), float(x[r0] - x[r0 - 1]) if r0 else 0.0))
        pdir = np.zeros(n, int); pk = np.full(n, -1)
        for r0, rK, dr, jp in lst:
            pdir[rK:] = dr; pk[rK:] = rK
        _PJ[key] = (lst, pdir, pk)
    return _PJ[key]


def union_ex(n, idea, Ls, exfn, ct, cp, cond_txt, yes_if, script, lines, yes, ext_txt, bt=None, bp=None):
    """like helper.union, but each line's extremum list comes from exfn(w, L). Base = the same extremums under bt / bp
    (or every extremum)."""
    def mk(a, b):
        def f(w):
            d, _ = H.get(w); out = []
            for L in Ls:
                ex = exfn(w, L)
                out += H.to_preds(ex, keep=lambda j, e: True if a is None else
                                  (a(w, d, j, e, ex) if e['kind'] == 'trough' else b(w, d, j, e, ex)))
            return out
        return f
    return H.run(n, idea, lines, ext_txt, cond_txt, yes_if, script, mk(ct, cp), mk(bt, bp), yes)


def show(tag=''):
    for w in H.TABLES:
        print(w, tag, " | ".join(H.ev_table(w)))


def far0_tr(w, t, L='ws30r'):
    """far side with no wait: L[t] < 50, L's last known extremum (rise rule) a trough < 23, not undercut since."""
    d, _ = H.get(w); s = C2.st(w, L)
    return d[L][t] < 50 and s['kind'][t] == -1 and s['val'][t] < 23 and C2.run_ext(w, L)[t] >= s['val'][t]


def far0_pk(w, t, L='ws30r'):
    d, _ = H.get(w); s = C2.st(w, L)
    return d[L][t] > 50 and s['kind'][t] == 1 and s['val'][t] > 77 and C2.run_ext(w, L)[t] <= s['val'][t]


FAR_BT = lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50
FAR_BP = lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50
FAR0_TXT = ('trough known at T, ws30r[T] < 50, the last ws30r extremum known by T (rise rule, 10 points, 2 h lookback) is a '
            'trough < 23, ws30r running min since its last cross under 50 not below it -> over77; mirror for a peak '
            '(ws30r[T] > 50, last ws30r extremum a peak > 77, not exceeded) -> under23')
PJ_TXT = ('ws30r post-jump direction: for the last ws30r 30-min seam (midnight grid) whose window is complete by T, ws30r '
          'at the last read <= 10 min after the seam minus ws30r at the first read after the seam')


def far_at_tr(w, t, L='ws30r', h=2):
    """far side with the wait counted from the row the ws30r trough SITS on (its 'at'), not the row it is known."""
    d, _ = H.get(w); s = C2.st(w, L)
    return (d[L][t] < 50 and s['kind'][t] == -1 and s['val'][t] < 23 and t - s['at'][t] > H.nrows(w, h)
            and C2.run_ext(w, L)[t] >= s['val'][t])


def far_at_pk(w, t, L='ws30r', h=2):
    d, _ = H.get(w); s = C2.st(w, L)
    return (d[L][t] > 50 and s['kind'][t] == 1 and s['val'][t] > 77 and t - s['at'][t] > H.nrows(w, h)
            and C2.run_ext(w, L)[t] <= s['val'][t])


L2 = ['ws3r', 'ws15r']
TXT_FARAT = ('[trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 whose row is more than 2 h '
             'before T, not undercut since -> over77; mirror for a peak -> under23]')


def extrema_seam(w, L, mins=10, LBh=2):
    """The seam known rule (HIS 1129 seam jump): searches as helper.extrema (cross under 50 starts a trough search,
    cross over 50 a peak search, candidate = lowest / highest over the 2 h lookback, not before the row after the
    previous extremum). The extremum is known at the end rK of the first post-jump window of L's own seam (the last read
    <= mins min after the seam) where L moved away from the candidate after the jump (trough: x[rK] > x[r0] and the
    candidate sits before r0; peak: mirror). If that never happens, known at the closing cross. One per search."""
    key = ('seam', w, L, mins, LBh)
    if key in H._EXC:
        return H._EXC[key]
    d, _ = H.get(w); x = d[L]; n = len(x); LB = H.nrows(w, LBh)
    lst, _, _ = post_jump(w, L, mins)
    end = {rK: r0 for r0, rK, dr, jp in lst}
    out = []; state = None; start = None; prev_at = -1; found = False

    def cand(t):
        lo = max(t - LB, prev_at + 1, 0); seg = x[lo:t + 1]
        return lo + (int(np.argmin(seg)) if state == 'trough' else int(np.argmax(seg)))
    for t in range(1, n):
        up = x[t - 1] <= 50 < x[t]; dn = x[t - 1] >= 50 > x[t]
        closing = (state == 'trough' and up) or (state == 'peak' and dn)
        if state is not None and not found and not closing and t in end:
            r0 = end[t]; a = cand(t)
            ok = (a < r0 and ((state == 'trough' and x[t] > x[r0]) or (state == 'peak' and x[t] < x[r0])))
            if ok:
                out.append({'kind': state, 'at': a, 'val': float(x[a]), 'known': t, 'start': start, 'closed': None})
                prev_at, found = a, True
        if closing:
            if not found:
                a = cand(t - 1)
                out.append({'kind': state, 'at': a, 'val': float(x[a]), 'known': t, 'start': start, 'closed': t})
                prev_at = a
            else:
                out[-1]['closed'] = t
            state = 'peak' if state == 'trough' else 'trough'; start, found = t, False
        elif state is None:
            if up:
                state, start = 'peak', t
            elif dn:
                state, start = 'trough', t
    H._EXC[key] = out
    return out


SEAM_EX_TXT = ('{L}: cross under 50 starts a trough search, cross over 50 a peak search; candidate = lowest / highest {L} '
               'over the 2 h lookback (not before the row after the previous extremum); known at the end of the first '
               'post-jump window of {L}\'s own {tf}-min seam (midnight grid; the last read <= 10 min after the seam) where '
               '{L} moved away from the candidate after the jump (trough: {L} at that read > {L} at the first read after '
               'the seam, the candidate before the seam; peak: mirror); else at the closing cross of 50; one per search')


_SD = {}


def stood(w, kind, L='ws30r', lim=None, h=2):
    """per row t: True when L's last KNOWN extremum of `kind` (rise rule) is deep (trough < 23 / peak > 77, or `lim`),
    was known more than h hours before t, and L has not gone beyond it from its known row to t (no new low / high).
    The ws30r side of 50 and any later extremum of the other kind are not read."""
    key = (w, kind, L, lim, h)
    if key not in _SD:
        d, _ = H.get(w); x = d[L]; n = len(x); W = H.nrows(w, h)
        out = np.zeros(n, bool)
        ex = [e for e in H.ex_of(w, L, 'rise', 10) if e['kind'] == kind]
        for a, e in enumerate(ex):
            end = ex[a + 1]['known'] if a + 1 < len(ex) else n
            deep = e['val'] < (lim or 23) if kind == 'trough' else e['val'] > (lim or 77)
            if not deep:
                continue
            for t in range(e['known'] + W + 1, end):
                if (kind == 'trough' and x[t] < e['val']) or (kind == 'peak' and x[t] > e['val']):
                    break
                out[t] = True
        _SD[key] = out
    return _SD[key]


L3 = ['ws3r', 'ws10r', 'ws15r']
STOOD_TXT = ('trough known at T, the last ws30r trough known by T (rise rule, 10 points, 2 h lookback) < 23, known more '
             'than 2 h before T, ws30r not below it on any row from its known row to T (the ws30r side of 50 not read) '
             '-> over77; mirror: the last ws30r peak > 77 known more than 2 h before T, not exceeded -> under23')


_LK = {}


def last_kn(w, kind, L='ws30r'):
    """per row t: (val, known row) of L's last extremum of `kind` known at or before t (rise rule, 10 points)."""
    key = (w, kind, L)
    if key not in _LK:
        d, _ = H.get(w); n = len(d[L]); v = np.full(n, np.nan); k = np.full(n, -10 ** 9)
        for e in H.ex_of(w, L, 'rise', 10):
            if e['kind'] == kind:
                v[e['known']:] = e['val']; k[e['known']:] = e['known']
        _LK[key] = (v, k)
    return _LK[key]


def wait_tr(w, t, h=2):
    """the last ws30r trough known by t is < 23 and was known more than h hours before t."""
    v, k = last_kn(w, 'trough'); return v[t] < 23 and t - k[t] > H.nrows(w, h)


def wait_pk(w, t, h=2):
    v, k = last_kn(w, 'peak'); return v[t] > 77 and t - k[t] > H.nrows(w, h)


def near_gate_tr(w, t):
    return C.est_tr_t(w, t) or C2.oob_tr(w, t)


def near_gate_pk(w, t):
    return C.est_pk_t(w, t) or C2.oob_pk(w, t)


def extrema_refound(x, LB, X=10):
    """The rise rule with the extremum re-found: inside one search (a cross under 50 starts a trough search, a cross over
    50 a peak search), the candidate is the lowest / highest value over the 2 h lookback (never before the row after the
    previous extremum of the other kind); a trough is known at the first row x >= candidate + X. If x later goes below
    that known trough inside the same search, a new candidate is tracked and a new trough is known again at + X
    (it replaces the last one); mirror for peaks. If nothing is known by the closing cross, known at the closing cross."""
    n = len(x); out = []; state = None; start = None; prev_other = -1; lastk = None

    def cand(t, lo0):
        lo = max(t - LB, lo0, 0); seg = x[lo:t + 1]
        return lo + (int(np.argmin(seg)) if state == 'trough' else int(np.argmax(seg)))
    lo0 = 0
    for t in range(1, n):
        up = x[t - 1] <= 50 < x[t]; dn = x[t - 1] >= 50 > x[t]
        closing = (state == 'trough' and up) or (state == 'peak' and dn)
        if state is not None and not closing:
            a = cand(t, lo0)
            beyond = lastk is None or (x[a] < lastk['val'] if state == 'trough' else x[a] > lastk['val'])
            if beyond and a > (lastk['at'] if lastk else -1):
                ok = (x[t] >= x[a] + X) if state == 'trough' else (x[t] <= x[a] - X)
                if ok:
                    lastk = {'kind': state, 'at': a, 'val': float(x[a]), 'known': t, 'start': start, 'closed': None}
                    out.append(lastk)
        if closing:
            if lastk is None:
                a = cand(t - 1, lo0)
                lastk = {'kind': state, 'at': a, 'val': float(x[a]), 'known': t, 'start': start, 'closed': t}
                out.append(lastk)
            lo0 = lastk['at'] + 1
            state = 'peak' if state == 'trough' else 'trough'; start = t; lastk = None
        elif state is None:
            if up:
                state, start = 'peak', t
            elif dn:
                state, start = 'trough', t
    return out


_RF = {}


def st_rf(w, L='ws30r'):
    if (w, L) not in _RF:
        d, _ = H.get(w); ex = extrema_refound(d[L], H.nrows(w, 2), 10)
        _RF[(w, L)] = (ex, H.state_arrays(len(d[L]), ex))
    return _RF[(w, L)]


def far_rf_tr(w, t, L='ws30r', h=2):
    d, _ = H.get(w); s = st_rf(w, L)[1]
    return (d[L][t] < 50 and s['kind'][t] == -1 and s['val'][t] < 23 and t - s['known'][t] > H.nrows(w, h)
            and C2.run_ext(w, L)[t] >= s['val'][t])


def far_rf_pk(w, t, L='ws30r', h=2):
    d, _ = H.get(w); s = st_rf(w, L)[1]
    return (d[L][t] > 50 and s['kind'][t] == 1 and s['val'][t] > 77 and t - s['known'][t] > H.nrows(w, h)
            and C2.run_ext(w, L)[t] <= s['val'][t])


def far_seam_tr(w, t, L='ws30r', nseam=1, mins=10):
    """far side with the wait read on the 60-min seam grid: T is at or after the end of the post-jump window
    (seam + `mins` min) of the nseam-th hh:00 seam after the row where ws30r's deep trough became known."""
    d, _ = H.get(w); s = C2.st(w, L)
    if not (d[L][t] < 50 and s['kind'][t] == -1 and s['val'][t] < 23 and C2.run_ext(w, L)[t] >= s['val'][t]):
        return False
    return _seam_wait_ok(w, s['known'][t], t, nseam, mins)


def far_seam_pk(w, t, L='ws30r', nseam=1, mins=10):
    d, _ = H.get(w); s = C2.st(w, L)
    if not (d[L][t] > 50 and s['kind'][t] == 1 and s['val'][t] > 77 and C2.run_ext(w, L)[t] <= s['val'][t]):
        return False
    return _seam_wait_ok(w, s['known'][t], t, nseam, mins)


def _seam_wait_ok(w, k, t, nseam, mins):
    d, _ = H.get(w)
    read = d['ts_ms'] + 55000
    per = 3600000
    first = (read[k] // per + 1) * per            # the first hh:00 seam after the known row's read
    seam = first + (nseam - 1) * per
    return read[t] >= seam + mins * 60000


def stream(w, Ls, tr, pk, tag=False):
    """the prediction stream of lines Ls under tr / pk: sorted unique (T, kind) [or (T, kind, line) with tag]."""
    d, _ = H.get(w); out = []
    for L in Ls:
        ex = H.ex_of(w, L, 'rise', 10)
        for j, e in enumerate(ex):
            ok = tr(w, d, j, e, ex) if e['kind'] == 'trough' else pk(w, d, j, e, ex)
            if ok:
                out.append((e['known'], 'over77' if e['kind'] == 'trough' else 'under23', L))
    out.sort()
    return out if tag else sorted(set((t, k) for t, k, _ in out))


def first_alarm(w, preds):
    """keep only the first prediction of each kind inside each ws30r stretch (between two ws30r crosses of 50)."""
    d, _ = H.get(w); up, dn = C.lc(w); seen, keep = set(), []
    for t, k in sorted(set(preds)):
        if not d['in_window'][t]:
            continue
        key = (max(up[t], dn[t]), k)
        if key not in seen:
            seen.add(key); keep.append((t, k))
    return keep


def every_ex(Ls):
    def f(w):
        out = []
        for L in Ls:
            out += H.to_preds(H.ex_of(w, L, 'rise', 10))
        return out
    return f


def gate66_tr(w, d, j, e, ex):
    t = e['known']
    return C2.far_tr(w, t) or ((near_gate_tr(w, t) or d['ws15r'][t] > 77) and C2.alt_tr(w, t) and C2.near_tr(w, t))


def gate66_pk(w, d, j, e, ex):
    t = e['known']
    return C2.far_pk(w, t) or ((near_gate_pk(w, t) or d['ws15r'][t] < 23) and C2.alt_pk(w, t) and C2.near_pk(w, t))


TXT66 = ('; the near-side gate (ws30r est. 2 h OR ws30r oob since its 50 cross) also opens when ws15r[T] > 77 (trough -> '
         'over77) / ws15r[T] < 23 (peak -> under23)')
FA_TXT = (', then only the first prediction of each kind (over77 / under23) after each ws30r cross of 50 is kept, until '
          'the next ws30r cross of 50; each lasts until the next ws60r-to-oob')


def confirm_alarm(w, tagged, need=2):
    """inside each ws30r stretch (between two ws30r crosses of 50), one prediction of each kind at the first row where
    `need` different lines have each given a prediction of that kind in the stretch."""
    d, _ = H.get(w); up, dn = C.lc(w); lines, done, keep = {}, set(), []
    for t, k, L in tagged:
        key = (max(up[t], dn[t]), k)
        if key in done:
            continue
        lines.setdefault(key, set()).add(L)
        if len(lines[key]) >= need:
            done.add(key)
            if d['in_window'][t]:
                keep.append((t, k))
    return keep

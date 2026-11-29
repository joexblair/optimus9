"""agent06 helper, sitting 4 (ledger 76-100): diagnostics + new extremum readers. Scoring stays h6b's (HIS 1129 rules)."""
import sys
import numpy as np

AG = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, AG)
sys.path.insert(0, AG + '/agent06')
import h6, h6b, h6c  # noqa: E402


def per_event(d, preds):
    """compact per-event view: for each event j: ts, kind, #correct, #wrong pointing to it, lead of the earliest correct."""
    R = h6b._resolve(d, preds)
    st = d['step']
    rows = []
    for j in range(len(d['ev_i'])):
        L = [r for r in R if r[2] == j]
        c = [r for r in L if r[3]]; w = [r for r in L if not r[3]]
        lead = (d['ev_i'][j] - c[0][0]) * st if c else None
        rows.append((d['ts_utc'][d['ev_i'][j]], 'O' if d['ev_s'][j] == 1 else 'U', len(c), len(w), lead))
    nores = [r for r in R if r[2] < 0]
    return rows, len(nores)


def show(d, preds, tag=''):
    rows, nr = per_event(d, preds)
    print(tag, ' '.join('%s%s:%d/%d@%s' % (r[0][5:16].replace(' ', 'T'), r[1], r[2], r[2] + r[3],
                                          ('%d' % r[4]) if r[4] is not None else '-') for r in rows), '| no-event wrong', nr)


def ext_seam_tf(d, line, tf, need=1):
    """E-seam read at the seams of another TF grid (tf minutes) - and with `need` consecutive seam steps away from the
    extremum (need=1 is E-seam's own rule). After the line crosses under 50, at a seam row of the tf grid whose step
    x[t] - x[t-1] > 0 (and the previous need-1 seam steps of that grid inside the stretch also > 0), the trough is the
    min over the 2 h lookback inside the stretch, known at t when the min sits before t and on a new row; peaks mirror."""
    key = ('eseamtf', line, tf, need)
    if key in d:
        return d[key]
    x = d[line]; lb = d['lb']
    ph = h6.phase(x)
    sr = h6c.seam_in_row(d, tf)
    out = []; pstart = 0; last_at = -1; hist = []
    for t in range(1, len(x)):
        if ph[t] != ph[t - 1]:
            pstart = t; last_at = -1; hist = []
        if ph[t] == 0 or not sr[t]:
            continue
        step = x[t] - x[t - 1]
        hist.append(step)
        lo = max(pstart, t - lb)
        seg = x[lo:t + 1]
        ok_up = len(hist) >= need and all(h > 0 for h in hist[-need:])
        ok_dn = len(hist) >= need and all(h < 0 for h in hist[-need:])
        if ph[t] == -1 and ok_up:
            at = lo + int(np.argmin(seg))
            if at < t and at != last_at:
                out.append({'known': t, 'side': 1, 'at': at, 'val': float(x[at])}); last_at = at
        elif ph[t] == 1 and ok_dn:
            at = lo + int(np.argmax(seg))
            if at < t and at != last_at:
                out.append({'known': t, 'side': -1, 'at': at, 'val': float(x[at])}); last_at = at
    d[key] = out
    return out


ESEAMB_TXT = ('E-seam-both: the E-seam rule where the seam must show both his reads: the jump (x[r0] - x[r0-1]) AND the '
              'post-jump direction (x[r10] - x[r0]) point away from the extremum (> 0 after a cross under 50, < 0 after a '
              'cross over 50); the trough / peak is the min / max over the 2 h lookback inside the stretch up to r10, '
              'known at r10, on a new row; r0 and r10 inside the same 50-side stretch')


def ext_seam_both(d, line, k=10.0):
    key = ('eseamb', line, k)
    if key in d:
        return d[key]
    x = d[line]; lb = d['lb']
    ph = h6.phase(x)
    S = h6c.seams(d, line, k)[0]
    pstart = np.zeros(len(x), int); p = 0
    for t in range(1, len(x)):
        if ph[t] != ph[t - 1]:
            p = t
        pstart[t] = p
    out = []; last = {}
    for s in S:
        t = s['rk']; r0 = s['r0']
        if ph[t] == 0 or ph[r0] != ph[t] or pstart[r0] != pstart[t] or t == r0:
            continue
        lo = max(pstart[t], t - lb); seg = x[lo:t + 1]
        if ph[t] == -1 and s['jump'] > 0 and s['post'] > 0:
            at = lo + int(np.argmin(seg)); side = 1
        elif ph[t] == 1 and s['jump'] < 0 and s['post'] < 0:
            at = lo + int(np.argmax(seg)); side = -1
        else:
            continue
        if at < r0 and last.get(pstart[t]) != at:
            out.append({'known': t, 'side': side, 'at': at, 'val': float(x[at])}); last[pstart[t]] = at
    d[key] = out
    return out


def grid_step(d, line, tf):
    """per row t: the line's step x[r0] - x[r0-1] at the latest seam r0 <= t of the tf-minute grid (nan before any)."""
    key = ('gstep', line, tf)
    if key in d:
        return d[key]
    x = d[line]; sr = h6c.seam_in_row(d, tf)
    out = np.full(len(x), np.nan); cur = np.nan
    for t in range(1, len(x)):
        if sr[t]:
            cur = x[t] - x[t - 1]
        out[t] = cur
    d[key] = out
    return out

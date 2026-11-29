"""agent08 helper, sitting 3: more per-row causal states of the source lines, built on h8 / h8b.

Every array here is causal: its value at row t uses rows <= t only.
"""
import numpy as np

import h8
import h8b

DAYS = h8.DAYS
SRC = h8.SRC


def rel_depth(table, line, rule='x50b'):
    """per row t: compares the line's last KNOWN trough with its last KNOWN peak (rule values, 2 h lookback).
    -1 = the trough is deeper (50 - trough > peak - 50), +1 = the peak is higher, 0 = equal or one of them unknown."""
    g = h8.get(table)
    key = ('reldepth', line, rule)
    if key in g:
        return g[key]
    vt = h8b.lastext_of(table, line, 'trough', rule)[0]
    vp = h8b.lastext_of(table, line, 'peak', rule)[0]
    dt = 50 - vt; dp = vp - 50
    out = np.where(np.isnan(dt) | np.isnan(dp), 0, np.sign(dp - dt)).astype(int)
    g[key] = out
    return out


def depth_sum(table, lines, rule='x50b'):
    """per row t: sum over `lines` of (last known peak - 50) - (50 - last known trough). <0: the troughs are deeper
    in total, >0: the peaks are higher. nan while any line has no known trough or peak."""
    g = h8.get(table)
    key = ('depthsum', tuple(lines), rule)
    if key in g:
        return g[key]
    s = 0.0
    for ln in lines:
        vt = h8b.lastext_of(table, ln, 'trough', rule)[0]
        vp = h8b.lastext_of(table, ln, 'peak', rule)[0]
        s = s + (vp - 50) - (50 - vt)
    g[key] = s
    return s


def preds_by_state(table, state, srcs=SRC, rule='x50b'):
    """trough of a source line predicts over77 when state[t] == -1; a peak predicts under23 when state[t] == +1"""
    return h8b.src_preds(table, lambda t, k, e, ln: (k == 'trough' and state[t] == -1) or (k == 'peak' and state[t] == 1),
                         list(srcs), rule)


def row_conc(table, state):
    """diagnostic only (truth used): per-row concordance of a +1/-1 state with the next event, in the window."""
    return h8b.concord(table, state)


def judge_vs(prec, ev_min, held_min=6):
    """judge: precision >= prec[tb] on each table, events >= ev_min, held >= held_min"""
    return lambda r: all(r[tb][0]['precision'] is not None and r[tb][0]['precision'] >= prec[tb]
                         and r[tb][0]['events_predicted'] >= ev_min and h8.held(*r[tb]) >= held_min for tb in r)


def stretch_rel(table, line):
    """per row t: the line's two most recent stretches compared, updated at each 50 cross. A stretch is the run of rows
    between two 50 crosses. At a cross over 50 the stretch below 50 has ended: its depth (50 - min) is compared with the
    height (max - 50) of the stretch above 50 before it; at a cross under 50, mirrored. -1 = the latest trough stretch is
    the deeper of the two, +1 = the latest peak stretch is the higher, 0 = not known yet. Known at the 50 cross row."""
    g = h8.get(table)
    key = ('stretchrel', line)
    if key in g:
        return g[key]
    x = g['d'][line]; n = len(x); out = np.zeros(n, int); cur = 0
    smin = smax = x[0]; last_dep = last_hgt = None
    for t in range(1, n):
        if x[t - 1] <= 50 < x[t]:          # the stretch below 50 ended at t-1
            last_dep = 50 - smin
            if last_hgt is not None:
                cur = -1 if last_dep > last_hgt else 1
            smax = x[t]
        elif x[t - 1] >= 50 > x[t]:        # the stretch above 50 ended
            last_hgt = smax - 50
            if last_dep is not None:
                cur = 1 if last_hgt > last_dep else -1
            smin = x[t]
        smin = min(smin, x[t]); smax = max(smax, x[t])
        out[t] = cur
    g[key] = out
    return out


def stretch_dur(table, line):
    """per row t: compares the durations (rows) of the line's last COMPLETED stretch below 50 and last completed stretch
    above 50 (a stretch = the rows between two 50 crosses; it is complete at the 50 cross that ends it).
    -1 = the stretch below 50 lasted longer, +1 = the stretch above 50 lasted longer, 0 = equal or not known yet."""
    g = h8.get(table)
    key = ('stretchdur', line)
    if key in g:
        return g[key]
    x = g['d'][line]; n = len(x); out = np.zeros(n, int); cur = 0
    start = 0; dlo = dhi = None
    for t in range(1, n):
        if x[t - 1] <= 50 < x[t]:
            dlo = t - start; start = t
        elif x[t - 1] >= 50 > x[t]:
            dhi = t - start; start = t
        else:
            out[t] = cur; continue
        if dlo is not None and dhi is not None:
            cur = int(np.sign(dhi - dlo))
        out[t] = cur
    g[key] = out
    return out

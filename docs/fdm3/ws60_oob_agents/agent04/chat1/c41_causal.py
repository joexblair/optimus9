"""Chat round 1 (agent04): C41 (agent09 entry 100) with its two seam-step thresholds read causally.
agent09's med_step() takes the median |seam step| of ws30r (and ws15r) over EVERY seam in the window, so a row at T uses
seams after T. Here M at row k = the median |x[r1] - x[r1-1]| over that line's own-TF seam rows r1 <= k, from the table's
first row (2026-09-27 22:00:00), as agent08 did for C48. Everything else is agent09's own code (idea89.mk(idea80.mk(35)),
idea68.b). Writes preds/C41c.json (same format as capture.py). Run: python3 c41_causal.py"""
import io, json, os, sys
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
A9 = os.path.join(ROOT, 'agent09')
sys.path.insert(0, ROOT); sys.path.insert(0, A9)
sys.dont_write_bytecode = True
import numpy as np
_o = sys.stdout; sys.stdout = io.StringIO()
import data as D
import h9, s4, idea68, idea80, idea87, idea89
sys.stdout = _o
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from capture import norm


def run_med(d, line):
    x = d[line]; n = len(x)
    sr = np.flatnonzero(D.seam_in_row(d, s4.TF[line])); sr = sr[sr > 0]
    st = np.abs(x[sr] - x[sr - 1])
    M = np.full(n, np.inf); j = 0
    for k in range(n):
        while j < len(sr) and sr[j] <= k:
            j += 1
        if j:
            M[k] = float(np.median(st[:j]))
    return M


def mk_c(base_f, line='ws30r'):
    def f(d):
        J = s4.jump_at(d, line); M = run_med(d, line)
        return s4.filt(base_f(d), lambda k, kd: J[k] * s4.kind_sign(kd) >= -M[k])
    return f


f_c = mk_c(mk_c(idea89.mk(idea80.mk(35))), 'ws15r')
f_w = idea87.mk(idea87.mk(idea89.mk(idea80.mk(35))), 'ws15r')     # agent09's own C41, for the row-by-row check

if __name__ == '__main__':
    got = {}
    for k in ('1min', '3min'):
        d = h9.load(k)
        Pc, Pw = f_c(d), f_w(d)
        got[k] = norm(d, Pc); got['b' + k] = norm(d, idea68.b(d))
        iw = d['in_window']
        m30, m15 = run_med(d, 'ws30r'), run_med(d, 'ws15r')
        w0 = int(np.flatnonzero(iw)[0])
        print(k, 'thresholds causal ws30r %.2f -> %.2f, ws15r %.2f -> %.2f | whole-window ws30r %.2f ws15r %.2f' % (
            m30[w0], m30[-1], m15[w0], m15[-1], idea87.med_step(d, 'ws30r'), idea87.med_step(d, 'ws15r')))
        sc, sw = set(map(tuple, Pc)), set(map(tuple, Pw))
        print(k, 'rows: causal %d, whole-window %d, only causal %d, only whole-window %d' % (len(sc), len(sw), len(sc - sw), len(sw - sc)))
        for t in sorted(sc ^ sw):
            print('    %s %s %s' % ('+causal' if t in sc else '-causal', d['ts_utc'][t[0]], t[1]))
    json.dump(got, open(os.path.join(ROOT, 'agent04', 'chat1', 'preds', 'C41c.json'), 'w'))

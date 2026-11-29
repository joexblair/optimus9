"""Chat round 1 (agent04): C48 (agent10 idea 95) with its seam-step threshold read causally, built independently of
agent08's c48_causal.py as a cross-check. agent10's med() takes the median |60-min seam step| of ws60r over the WHOLE
table (rows after T). Here the threshold at row k = the median over the 60-min seam rows s <= k, from the table's first
row (2026-09-27 22:00:00). Everything else is agent10's own i95 code. Writes preds/C48c.json. Run: python3 -B c48_causal.py"""
import io, json, os, sys
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
A10 = os.path.join(ROOT, 'agent10')
sys.path.insert(0, ROOT); sys.path.insert(0, A10); sys.dont_write_bytecode = True
import numpy as np
_o = sys.stdout; sys.stdout = io.StringIO()
import data as D
import h10 as H, h10x as X, h10y as Y, i95
sys.stdout = _o
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from capture import norm


def run_med(d):
    x = d['ws60r']; n = len(x)
    s = np.flatnonzero(np.asarray(D.seam_in_row(d, 60), bool)); s = s[s > 0]
    st = np.abs(x[s] - x[s - 1]); M = np.full(n, np.inf); j = 0
    for k in range(n):
        while j < len(s) and s[j] <= k:
            j += 1
        if j:
            M[k] = float(np.median(st[:j]))
    return M


def gen_c(d):
    i, k = i95.trig(d)
    st = Y.seam_step(d, 'ws60r', 60)[i]
    a = X.beyond(d, i, k)
    b = X.infence(d, i) & (X.sg(k) * st >= run_med(d)[i])
    b[b] = Y.recross(d, i[b], k[b])
    m = a | b
    return i[m], k[m]


if __name__ == '__main__':
    os.chdir(A10)
    got = {}
    for k in ('1min', '3min'):
        d = H.load(k)
        got[k] = norm(d, gen_c(d)); got['b' + k] = norm(d, i95.trig(d))
        M = run_med(d); w0 = int(np.flatnonzero(d['in_window'])[0])
        print(k, 'threshold at window open %.3f, at the end %.3f (whole table %.3f)' % (M[w0], M[-1], __import__('i80').med(d)))
    json.dump(got, open(os.path.join(ROOT, 'agent04', 'chat1', 'preds', 'C48c.json'), 'w'))

"""agent03 chat round 4: cut test for the turn-rule fence part (agent10 h10y.ex_rows rule='turn' + h10x.beyond) on all
five lines (TL5, which holds T3, T3q, T3h, T4 and i52 line by line). For each cut row c, the table is cut to rows 0..c
and the part is rebuilt; the calls at rows <= c must equal the full-table calls at rows <= c.
Bar, set before the run: 0 changed calls at every cut, on both tables. 20 cuts per table, evenly spaced in the window.
python3 -B chat4_cut.py  (cwd agent03/, writes outside agent03/ refused)"""
import os, sys
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ROOT + '/agent03')
import chat3_dump as C3
g = {}
exec(C3.GUARD, g)
sys.path.insert(0, ROOT + '/agent10'); sys.path.insert(1, ROOT)
os.chdir(ROOT + '/agent03')
import io
_o = sys.stdout; sys.stdout = io.StringIO()
import numpy as np, h10 as H, h10x as X, h10y as Y
sys.stdout = _o
L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')


def calls(d):
    i, k, r, v, l = Y.ex_rows(d, L5, rule='turn')
    m = X.beyond(d, i, k)
    return set(zip(i[m].tolist(), k[m].tolist()))


for tb in ('1min', '3min'):
    d = H.load(tb)
    full = calls(d)
    w0 = int(np.flatnonzero(d['in_window'])[0]); n = len(d['ws60r'])
    cuts = np.linspace(w0 + 60, n - 2, 20).astype(int)
    bad = 0
    for c in cuts:
        e = {ln: d[ln][:c + 1] for ln in L5 + ('ws60r',)}
        e['lb'] = d['lb']; e['k'] = d['k']; e['step'] = d['step']
        got = calls(e)
        want = set(x for x in full if x[0] <= c)
        bad += int(got != want)
    print(tb, 'cuts', len(cuts), 'cuts with a changed call', bad, 'calls in full', len(full))

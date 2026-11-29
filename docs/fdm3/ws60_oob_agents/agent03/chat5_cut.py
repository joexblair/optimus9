"""agent03 chat round 5: cut test on agent01's own turn-rule build (agent01/r4/get4.py my_turn, the added part of C80,
C81 and C82), on all five lines (it builds each line on its own, so this covers ws3r and ws3r ws15r ws30r too).
For each cut row c the table is cut to rows 0..c and the part is rebuilt; the calls at rows <= c must equal the
full-table calls at rows <= c. Bar, set before the run: 0 changed calls at every cut, on both tables. 20 cuts per
table, evenly spaced in the window. Only my_turn() is called (get4.build(), which writes, is not).
python3 -B chat5_cut.py  (cwd agent03/, writes outside agent03/ refused)"""
import importlib.util, io, os, sys
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ROOT + '/agent03')
import chat3_dump as C3
g = {}
exec(C3.GUARD, g)
sys.path.insert(0, ROOT)
os.chdir(ROOT + '/agent03')
_o = sys.stdout; sys.stdout = io.StringIO()
import numpy as np
import data as D
sp = importlib.util.spec_from_file_location('a01get4', ROOT + '/agent01/r4/get4.py')
m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
sys.stdout = _o
L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')

for tb in ('1min', '3min'):
    d = D.load(tb); d['_k'] = tb
    full = set(m.my_turn(d, L5))
    w0 = int(np.flatnonzero(d['in_window'])[0]); n = len(d['ws60r'])
    cuts = np.linspace(w0 + 60, n - 2, 20).astype(int)
    bad = 0
    for c in cuts:
        e = {ln: d[ln][:c + 1] for ln in L5 + ('ws60r',)}
        e['_k'] = tb
        got = set(m.my_turn(e, L5))
        want = set(x for x in full if x[0] <= c)
        bad += int(got != want)
    print(tb, 'cuts', len(cuts), 'cuts with a changed call', bad, 'calls in full', len(full))

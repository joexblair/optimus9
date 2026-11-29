"""round 2 knob curve, part C (agent03's own modules, read only): C53 = C11 with the post-seam read filter on its calls
made while 23 <= ws60r <= 77. The read = ws60r at the last row read <= b min after the hh:00 seam minus ws60r at the
last row read <= a min after it (C53: a = 5, b = 10, his "5-10 minutes"), and the call is kept when read > x
(over77) / < -x (under23); C53: x = 0. -> r2_knob/a03_<a>_<b>_<x>.json"""
import json, os, sys
sys.dont_write_bytecode = True
A3 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03'
os.chdir(A3); sys.path.insert(0, A3); sys.path.insert(1, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import numpy as np
import data as D, h3, importlib
import chat1_seam as Q
mod = importlib.import_module('ideas2')
OUT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat/r2_knob'


def intent(d, a, b):
    s = np.flatnonzero(D.seam_in_row(d, 60)); w = d['ws60r']; ms = D.minutes_since_seam(d, 60); sir = D.seam_in_row(d, 60)
    out = np.full(d['n'], np.nan); cur = np.nan; nk = {}
    for s0 in s:
        hr = [s0]
        while hr[-1] + 1 < d['n'] and not sir[hr[-1] + 1]:
            hr.append(hr[-1] + 1)                               # the rows of this hour, up to the next 60-min seam
        ra = [i for i in hr if ms[i] <= a]
        rb = [i for i in hr if ms[i] <= b]
        if ra and rb and rb[-1] > ra[-1]:
            nk[rb[-1]] = w[rb[-1]] - w[ra[-1]]
    for t in range(d['n']):
        if t in nk:
            cur = nk[t]
        out[t] = cur
    return out


def filt(d, preds, read, x):
    w = d['ws60r']; out = []
    for p, k in preds:
        if 23 <= w[p] <= 77:
            v = read[p]
            if np.isnan(v) or (k == 'over77' and not v > x) or (k == 'under23' and not v < -x):
                continue
        out.append((p, k))
    return out


for spec in sys.argv[1:]:
    a, b, x = (float(z) for z in spec.split('_'))
    r = {}
    for k in ('1min', '3min'):
        d = h3.get(k)
        P = sorted(set((int(p[0]), {'over77': 'over77', 'under23': 'under23', 'trough': 'over77', 'peak': 'under23'}.get(p[1], p[1]) if isinstance(p[1], str) else ('over77' if int(p[1]) == 1 else 'under23')) for p in mod.IDEAS[48][1](d)[0]))
        if spec == '5_10_0':
            assert filt(d, P, intent(d, 5, 10), 0) == Q.filt(d, P, Q.intent(d)), 'not C53'
        r[k] = sorted(set(filt(d, P, intent(d, a, b), x)))
    json.dump(r, open(OUT + '/a03_%s.json' % spec, 'w'))

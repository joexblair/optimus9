"""probe: idea 59 predictions, line states at T for OK vs BAD (steering print, not a ledger entry)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import numpy as np, helper as H, cond2 as C2, cond3 as C3, cond4 as C4
w = sys.argv[1] if len(sys.argv) > 1 else '1min'
d, ev, evi, evk = C4.evinfo(w)
tg = C3.stream(w, C4.L3, C2.TR47, C2.PK47, tag=True)
rows = []
for t, k, L in tg:
    if not d['in_window'][t]: continue
    j = int(np.searchsorted(evi, t, side='right'))
    if j >= len(evi): continue
    ok = evk[j] == k
    sg = 1 if k == 'over77' else -1
    f = {}
    for M in ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'):
        f[M] = d[M][t]
    s15 = C2.st(w, 'ws15r'); s10 = C2.st(w, 'ws10r')
    f['ord'] = sum(1 for a, b in (('ws3r','ws10r'),('ws10r','ws15r'),('ws15r','ws30r')) if sg * (d[a][t] - d[b][t]) > 0)
    f['15ex'] = s15['val'][t] * (1 if s15['kind'][t] == sg * -1 else -1)
    f['part'] = C4.part_of(w, t, k)
    f['since_prev_ev'] = (t - evi[j - 1]) * H.STEP[w] if j else -1
    rows.append((ok, k, f))
for part in ('near', 'far'):
    for ok in (True, False):
        R = [f for o, k, f in rows if o == ok and f['part'] == part]
        if not R: continue
        print(part, 'OK ' if ok else 'BAD', len(R), ' '.join('%s %.1f' % (c, np.median([sgn(f, c) for f in R])) for c in ('ws3r','ws10r','ws15r','ws30r','ord','since_prev_ev')) if False else '')
def g(f, c, k):
    sg = 1 if k == 'over77' else -1
    return (f[c] - 50) * sg if c.startswith('ws') else f[c]
for part in ('near', 'far'):
    for ok in (True, False):
        R = [(k, f) for o, k, f in rows if o == ok and f['part'] == part]
        if not R: continue
        print(part, 'OK ' if ok else 'BAD', len(R), ' '.join('%s %.1f' % (c, np.median([g(f, c, k) for k, f in R])) for c in ('ws3r','ws5r','ws10r','ws15r','ws30r','ord','since_prev_ev')))
        print('   ord dist', np.bincount([f['ord'] for k, f in R], minlength=4))

"""steering only: at every in-window row, how well does a feature's sign call the kind of the NEXT ws60r-to-oob."""
import numpy as np, h9
def roll_mean(x, L):
    c = np.cumsum(np.r_[0, x]); out = np.full(len(x), np.nan)
    for i in range(len(x)):
        lo = max(0, i - L + 1); out[i] = (c[i+1] - c[lo]) / (i + 1 - lo)
    return out
for k in ('1min','3min'):
    d = h9.load(k); ev = d['ev']; ei = np.array([e['i'] for e in ev]); ek = np.array([e['kind']=='over77' for e in ev])
    idx = np.flatnonzero(d['in_window']); j = np.searchsorted(ei, idx, side='right'); m = j < len(ei); idx, j = idx[m], j[m]
    y = ek[j]
    feats = {}
    for n in h9.LINES5:
        feats[n+'>50'] = d[n][idx] > 50
        feats[n+' 2hmean>50'] = roll_mean(d[n], d['L2h'])[idx] > 50
    feats['mean5>50'] = np.mean([d[n][idx] for n in h9.LINES5], 0) > 50
    feats['mean5 2hmean>50'] = np.mean([roll_mean(d[n], d['L2h'])[idx] for n in h9.LINES5], 0) > 50
    print(k, 'rows', len(idx), 'next=over77 share %.3f' % y.mean())
    for f, v in feats.items():
        print('  %-18s acc %.3f  (hi->over77 %d/%d, lo->under23 %d/%d)' % (f, (v == y).mean(), (v & y).sum(), v.sum(), (~v & ~y).sum(), (~v).sum()))

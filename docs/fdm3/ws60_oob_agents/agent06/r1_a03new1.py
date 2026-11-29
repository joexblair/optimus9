"""Chat round 1: agent03's NEW1 rebuilt from its rule text (not its code): C11's predictions (captured from agent03's own
builder, r1/preds_agent03.json) where a call made while 23 <= ws60r[T] <= 77 is kept only when ws60r's latest known
5-10 min post-seam direction agrees (> 0 for over77, < 0 for under23). The direction for each hh:00 seam = ws60r at the
last row read <= 10 min after the seam minus ws60r at the last row read <= 5 min after it, known at the first row of
the two that holds both (the <= 10 min row); before that the previous seam's value is used. Calls with ws60r < 23 or
> 77 are kept. Writes r1/preds_a03new.json. Run: python3 r1_a03new1.py"""
import json
import numpy as np
import r1_score as S
D = S.D
P = S.load_all()
out = {'A3-NEW1': {}}
for k in ('1min', '3min'):
    t = S.table(k); d = t['d']; w = d['ws60r']; n = len(w)
    seam = D.seam_in_row(d, 60); ms = D.minutes_since_seam(d, 60)
    val = np.full(n, np.nan); cur = np.nan
    known = {}
    for a in np.flatnonzero(seam):
        b = a
        rows = [a]
        while b + 1 < n and not seam[b + 1]:
            b += 1; rows.append(b)
        r5 = [i for i in rows if ms[i] <= 5.0]
        r10 = [i for i in rows if ms[i] <= 10.0]
        if r5 and r10 and r10[-1] > r5[-1]:
            known[r10[-1]] = w[r10[-1]] - w[r5[-1]]
    for r in range(n):
        if r in known:
            cur = known[r]
        val[r] = cur
    keep = []
    for ts, kind in P['C11'][k]:
        r = t['row'][ts]
        if 23 <= w[r] <= 77:
            v = val[r]
            if np.isnan(v) or (kind == 'over77' and not v > 0) or (kind == 'under23' and not v < 0):
                continue
        keep.append((ts, kind))
    out['A3-NEW1'][k] = keep
json.dump(out, open(S.R1 + '/preds_a03new.json', 'w'))
for k in ('1min', '3min'):
    print(S.fmt('A3-NEW1', k, S.score(k, out['A3-NEW1'][k])))

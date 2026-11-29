"""Chat round 1: does ws60r's own 5-10 min post-seam direction (agent03's I read, rebuilt in r1_a03new1.py) call gap 2
without the five lines? References, not candidates (no extremum in CTL-E / CTL-F):
  CTL-E  every row: the only armed kind when exactly one is armed; when both are armed, the kind I points to
         (I > 0 -> over77, I < 0 -> under23)
  CTL-F  CTL-E's kind at every ws3r E1 extremum row whose own kind equals it (trough -> over77, peak -> under23)
  CTL-G  every row where both kinds are armed: the kind I points to (the ambiguous rows only)
Run: python3 r1_ctl_seam.py"""
import json
import numpy as np
import h6
import h6b
import r1_score as S
D = S.D
out = {}
for k in ('1min', '3min'):
    t = S.table(k); d = t['d']; w = d['ws60r']; n = len(w); ao, au = t['arm']; ts = d['ts_utc']
    seam = D.seam_in_row(d, 60); ms = D.minutes_since_seam(d, 60)
    known = {}
    for a in np.flatnonzero(seam):
        rows = [a]; b = a
        while b + 1 < n and not seam[b + 1]:
            b += 1; rows.append(b)
        r5 = [i for i in rows if ms[i] <= 5.0]; r10 = [i for i in rows if ms[i] <= 10.0]
        if r5 and r10 and r10[-1] > r5[-1]:
            known[r10[-1]] = w[r10[-1]] - w[r5[-1]]
    I = np.full(n, np.nan); cur = np.nan
    for r in range(n):
        cur = known.get(r, cur); I[r] = cur
    def kind(r):
        if ao[r] != au[r]:
            return 'over77' if ao[r] else 'under23'
        if np.isnan(I[r]) or I[r] == 0:
            return None
        return 'over77' if I[r] > 0 else 'under23'
    K = [kind(r) for r in range(n)]
    out.setdefault('CTL-E', {})[k] = [(ts[r], K[r]) for r in range(n) if K[r]]
    ex = h6.ext_close(h6b.load(k), 'ws3r')
    out.setdefault('CTL-F', {})[k] = [(ts[e['known']], K[e['known']]) for e in ex
                                      if K[e['known']] == ('over77' if e['side'] == 1 else 'under23')]
    out.setdefault('CTL-G', {})[k] = [(ts[r], K[r]) for r in range(n) if K[r] and ao[r] and au[r]]
json.dump(out, open(S.R1 + '/preds_ctl_seam.json', 'w'))
for c in out:
    for k in ('1min', '3min'):
        print(S.fmt(c, k, S.score(k, out[c][k])))

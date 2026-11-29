"""Chat round 1: line-free and order-only references, scored by r1_score (not candidates).
  CTL-A  every row: the kind opposite to the last ws60r-to-oob at or before T (rows before the first event: none)
  CTL-B  every row: the armed kind when exactly one kind is armed (r1_score.armed, ws60r rows at or before T)
  CTL-C  every ws3r E1 extremum (trough -> over77, peak -> under23) whose kind is opposite to the last event
  CTL-D  every ws3r E1 extremum whose kind is the only armed kind
Writes r1/preds_controls.json. Run: python3 r1_controls.py"""
import json
import numpy as np
import h6
import h6b
import r1_score as S
out = {}
for k in ('1min', '3min'):
    t = S.table(k); d = t['d']; ei, ek = t['ei'], t['ek']; ao, au = t['arm']
    n = len(d['ws60r'])
    lastk = [None] * n
    j = -1
    for r in range(n):
        while j + 1 < len(ei) and ei[j + 1] <= r:
            j += 1
        lastk[r] = ek[j] if j >= 0 else None
    opp = lambda r: None if lastk[r] is None else ('over77' if lastk[r] == 'under23' else 'under23')
    arm = lambda r: None if ao[r] == au[r] else ('over77' if ao[r] else 'under23')
    ex = h6.ext_close(h6b.load(k), 'ws3r')
    kind = lambda e: 'over77' if e['side'] == 1 else 'under23'
    ts = d['ts_utc']
    out.setdefault('CTL-A', {})[k] = [(ts[r], opp(r)) for r in range(n) if opp(r)]
    out.setdefault('CTL-B', {})[k] = [(ts[r], arm(r)) for r in range(n) if arm(r)]
    out.setdefault('CTL-C', {})[k] = [(ts[e['known']], kind(e)) for e in ex if opp(e['known']) == kind(e)]
    out.setdefault('CTL-D', {})[k] = [(ts[e['known']], kind(e)) for e in ex if arm(e['known']) == kind(e)]
json.dump(out, open(S.R1 + '/preds_controls.json', 'w'))
for c in out:
    for k in ('1min', '3min'):
        print(S.fmt(c, k, S.score(k, out[c][k])))

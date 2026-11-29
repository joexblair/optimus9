"""Chat round 1: calls AGAINST the event order (the kind equal to the last ws60r-to-oob at or before T, a repeat call)
versus calls WITH it. Only a repeat call can carry what the event order does not; this week has one repeat event
(2026-09-29 08:00:00 over77 after 2026-09-28 16:26/27 over77). Per candidate and table: repeat calls C/P, the gaps they
sit in (right / wrong), with-order calls C/P. Rows before the first event (no order) are counted apart.
Run: python3 r1_against.py [cid ...]"""
import json
import sys
import r1_score as S
P = S.load_all()
P.update(json.load(open(S.R1 + '/preds_controls.json')))
ids = sys.argv[1:] or sorted(P)
print('| id | table | repeat calls C/P | gaps with a repeat call: all right / any wrong | with-order calls C/P | before the first event C/P |')
print('|---|---|---|---|---|---|')
for c in ids:
    for k in ('1min', '3min'):
        t = S.table(k); s = S.score(k, P[c][k]); ek = t['ek']
        rep = [(j, ok) for r, kind, j, ok in s['_rows'] if j >= 1 and kind == ek[j - 1]]
        wo = [ok for r, kind, j, ok in s['_rows'] if j >= 1 and kind != ek[j - 1]]
        pre = [ok for r, kind, j, ok in s['_rows'] if j == 0]
        by = {}
        for j, ok in rep:
            by.setdefault(j, []).append(ok)
        print('| %s | %s | %d/%d | %d / %d | %d/%d | %d/%d |' % (c, k, sum(o for _, o in rep), len(rep), sum(1 for v in by.values() if all(v)),
              sum(1 for v in by.values() if not all(v)), sum(wo), len(wo), sum(pre), len(pre)))

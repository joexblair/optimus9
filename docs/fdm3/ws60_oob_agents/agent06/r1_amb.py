"""Chat round 1: the part of each candidate the ws60r structure does not decide.
Both-armed rows = rows where over77 AND under23 are armed (ws60r has crossed 50 since the last cross of each kind), so
either kind's next cross would count. On every other row exactly one kind can be the next ws60r-to-oob unless ws60r
first crosses 50 (CTL-B: 6354/6688 and 2116/2227 right). Per candidate and table: predictions on both-armed rows C/P,
gaps (events) with such a call / gaps whose both-armed calls are all right, and the first both-armed call's minutes
before its event. Run: python3 r1_amb.py [cid ...]"""
import json
import sys
import r1_score as S
P = S.load_all()
P.update(json.load(open(S.R1 + '/preds_controls.json')))
ids = sys.argv[1:] or sorted(P)
print('| id | table | both-armed C/P | gaps with a call | gaps all right | gap 2 (O->O) C/P | gap 2 first right call, min before | other gaps C/P |')
print('|---|---|---|---|---|---|---|---|')
for c in ids:
    for k in ('1min', '3min'):
        t = S.table(k); ao, au = t['arm']; s = S.score(k, P[c][k]); d = t['d']
        A = [(r, kind, j, ok) for r, kind, j, ok in s['_rows'] if ao[r] and au[r]]
        by = {}
        for r, kind, j, ok in A:
            by.setdefault(j, []).append(ok)
        g2 = by.get(2, [])
        f2 = [r for r, kind, j, ok in A if j == 2 and ok]
        oth = [ok for r, kind, j, ok in A if j != 2]
        print('| %s | %s | %d/%d | %d | %d | %d/%d | %s | %d/%d |' % (c, k, sum(x[3] for x in A), len(A), len(by), sum(1 for v in by.values() if all(v)),
              sum(g2), len(g2), '-' if not f2 else (t['ei'][2] - f2[0]) * t['step'], sum(oth), len(oth)))

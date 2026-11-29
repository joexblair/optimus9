"""chat round 4 (agent02): room left to the fence ceiling. For the 15 events whose gap has a row with ws60r beyond the
fence on the event's side, the sum and the largest of (ceiling lead - earliest-correct lead). run: python3 -B ceil4.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import final4 as F  # noqa: E402
Z, S = F.Z, F.S
print('| id | table | fence events | sum of (ceiling - lead), min | largest (event #) | events at the ceiling |')
print('|---|---|---|---|---|---|')
for c in ('C54', 'C78', 'NEW1', 'C65', 'C79', 'C47', 'C56', 'NEW2', 'C12', 'NEW3'):
    for k in Z.K:
        ce = Z.ceiling(k); r = S.score(k, Z.preds(c)[k])['lead_by_event']
        g = {j: ce[j] - (r[j] or 0) for j in ce if ce[j] is not None}
        jm = max(g, key=g.get)
        print('| %s | %s | %d | %d | %d (#%d) | %d |' % (c, k, len(g), sum(g.values()), g[jm], jm, sum(1 for v in g.values() if v == 0)))

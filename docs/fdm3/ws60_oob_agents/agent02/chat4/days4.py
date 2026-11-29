"""chat round 4 (agent02): days held for NEW1-NEW3 = days whose precision is above that day's base (base rows and calls
of that day only; per kind then at ws60r level, as final4.py). run: python3 -B days4.py > logs_days4.txt"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0, HERE)
import final4 as F  # noqa: E402
Z, S = F.Z, F.S
print('| id | table | day | C/P | base | held |')
print('|---|---|---|---|---|---|')
for c, b in (('NEW1', 'B_NEW1'), ('NEW2', 'B_NEW2'), ('NEW3', 'B_NEW3')):
    for k in Z.K:
        r = S.score(k, Z.preds(c)[k]); n = 0
        for day in S.DAYS:
            P = [p for p in Z.preds(c)[k] if p[0][5:10] == day]
            B = [p for p in Z.preds(b)[k] if p[0][5:10] == day]
            cc, pp = r['per_day'][day]
            if not pp:
                print('| %s | %s | %s | 0/0 | - | no |' % (c, k, day)); continue
            bs = Z.base_kind(k, B, P)
            h = cc / pp > bs; n += h
            print('| %s | %s | %s | %d/%d | %.3f | %s |' % (c, k, day, cc, pp, bs, 'yes' if h else 'no'))
        print('| %s | %s | held | %d / 7 | | |' % (c, k, n))

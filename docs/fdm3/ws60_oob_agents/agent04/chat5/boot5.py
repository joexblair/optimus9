"""Chat round 5 (agent04): test B5 - the event bootstrap (agent03's method: resample the 17 events with replacement,
20,000 draws, seed 3; SETTLED = A > B in >= 95% of draws on both tables) on every step in dispute this round and on
every gain the grow test G5 (jack5.py) found. Run with both lead conventions: 'earliest' (lead17) and 'called' (run17).
Also prints, per step, the lead17 gain on each table beside the same rule's own 1min-to-3min lead17 difference.
Steps (A over B): C80 / C78 (slot 1), C81 / C56 (slot 4), C82 / C12, C82 / C89, C89 / C12 (slot 5), and the G5 gains
C78 + C53, C78 + C23, C80 + C53, C80 + C23, C47 + C19, C47 + C4, C82 + C18 over their slot id.
Run: python3 -B boot5.py"""
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import jack5 as J5  # noqa: E402

J = J5.J
STEPS = [('C80', 'C78'), ('C81', 'C56'), ('C82', 'C12'), ('C82', 'C89'), ('C89', 'C12'),
         ('C78+C53', 'C78'), ('C78+C23', 'C78'), ('C80+C53', 'C80'), ('C80+C23', 'C80'),
         ('C47+C19', 'C47'), ('C47+C4', 'C47'), ('C82+C18', 'C82')]


def get(cid):
    if '+' in cid:
        a, b = cid.split('+')
        return J5.union(a, b)
    return J.g(cid)


def pe(cid):
    G = get(cid)
    out = {}
    for k in ('1min', '3min'):
        P = J.per_event(k, G[k])
        out[k] = (np.array([P.get(j, (None, None, 0))[0] or 0 for j in range(17)], float),
                  np.array([P.get(j, (None, None, 0))[1] or 0 for j in range(17)], float))
    return out


def main():
    rng = np.random.default_rng(3)
    draws = rng.integers(0, 17, size=(20000, 17))
    print('| A over B | convention | events A > B / = / < , 1m ; 3m | draws A > B 1m / 3m | verdict | lead gain 1m / 3m (min) | A own 1m - 3m lead (min) |')
    print('|---|---|---|---|---|---|---|')
    for a, b in STEPS:
        A, B = pe(a), pe(b)
        for ci, conv in ((0, 'earliest'), (1, 'called')):
            cnt, fr, gain, own = [], [], [], None
            for k in ('1min', '3min'):
                x, y = A[k][ci], B[k][ci]
                cnt.append('%d / %d / %d' % ((x > y).sum(), (x == y).sum(), (x < y).sum()))
                fr.append(float(((x[draws].mean(1) - y[draws].mean(1)) > 1e-9).mean()))
                gain.append(x.mean() - y.mean())
            own = A['1min'][ci].mean() - A['3min'][ci].mean()
            v = 'SETTLED' if min(fr) >= .95 else 'OPEN'
            print('| %s over %s | %s | %s ; %s | %.3f / %.3f | %s | %+.1f / %+.1f | %+.1f |' % (
                a, b, conv, cnt[0], cnt[1], fr[0], fr[1], v, gain[0], gain[1], own))


if __name__ == '__main__':
    main()

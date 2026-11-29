"""Chat round 4 (agent04): the dp knob of the turn-rule fence part (agent10's 10 points), inside the unions.
C78(dp) = C54 + T3(dp), C79(dp) = C65 + T4(dp), U2(dp) = C54 + T5(dp). Members from chat4/preds (capture4.py, turn4.py dp).
Bar (set before the run): every dp keeps 0 wrong gaps and 17 / 17 events on both tables; U2(dp) is never shorter than
C78(dp) on any event.
Also checks that the dp 10 builds of turn4.py score the same rows as capture4.py's T3 / T4 / T5.
Run: python3 -B dp4.py"""
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
sys.path.insert(0, os.path.join(HERE, '..', 'chat3'))
import score as S  # noqa: E402
import score3 as S3  # noqa: E402

PR = os.path.join(HERE, 'preds')
DPS = ('5', '7.5', '10', '12.5', '15', '20')


def g(c):
    return json.load(open(os.path.join(PR, c + '.json')))


def union(mem):
    G = [g(c) for c in mem]
    out = {}
    for k in ('1min', '3min'):
        for pre in ('', 'b'):
            seen = set()
            for x in G:
                seen |= set((t, kd) for t, kd, _ in x[pre + k])
            out[pre + k] = sorted([t, kd, None] for t, kd in seen)
    return out


def main():
    for t in ('T3', 'T4', 'T5'):
        for k in ('1min', '3min'):
            a, b = S3.rows(k, g(t)[k]), S3.rows(k, g(t + 'dp10')[k])
            print('%s %s capture4 vs turn4 dp 10: %d vs %d rows, identical %s' % (t, k, len(a), len(b), a == b))
    print()
    print('| dp | union | 1min C/P | 3min C/P | events 1m / 3m | gaps with a wrong 1m ; 3m | m17e 1m / 3m | U2 vs C78: events longer / shorter 1m ; 3m |')
    print('|---|---|---|---|---|---|---|---|')
    res = {}
    for q in DPS:
        res[q] = {}
        for name, mem in (('C78', ['C1', 'C16', 'C41c', 'T3dp' + q]), ('U2', ['C1', 'C16', 'C41c', 'T5dp' + q]),
                          ('C79', ['C65', 'T4dp' + q])):
            G = union(mem)
            res[q][name] = {k: S3.stats(k, G[k], G['b' + k]) for k in ('1min', '3min')}
        for name in ('C78', 'U2', 'C79'):
            s1, s3 = res[q][name]['1min'], res[q][name]['3min']
            cmp = '-'
            if name == 'U2':
                cc = []
                for k in ('1min', '3min'):
                    U, B = res[q]['U2'][k]['per_event'], res[q]['C78'][k]['per_event']
                    lu = [(U[e][0] or 0) for e in U]; lb = [(B[e][0] or 0) for e in U]
                    cc.append('%d / %d' % (sum(x > y for x, y in zip(lu, lb)), sum(x < y for x, y in zip(lu, lb))))
                cmp = ' ; '.join(cc)
            print('| %s | %s | %d/%d | %d/%d | %d / %d | %d ; %d | %.1f / %.1f | %s |' % (
                q, name, s1['C'], s1['P'], s3['C'], s3['P'], s1['evp'], s3['evp'], s1['gw'], s3['gw'], s1['m17e'], s3['m17e'], cmp))
    json.dump({q: {n: {k: {x: v for x, v in s.items() if x in ('P', 'C', 'evp', 'gw', 'm17e', 'per_event')} for k, s in r.items()}
                   for n, r in rr.items()} for q, rr in res.items()}, open(os.path.join(HERE, 'dp4.json'), 'w'), indent=0, default=str)


if __name__ == '__main__':
    main()

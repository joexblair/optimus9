"""Chat round 4 (agent06): add the turn-rule fence part (agent10 idea 52's rule: h10y.ex_rows(d, lines, rule='turn',
dp=10) filtered by h10x.beyond, i.e. a turn-rule trough known while ws60r < 23 calls over77, a peak known while
ws60r > 77 calls under23) to EVERY causal candidate that reads ws60r, on that candidate's own non-ws60r lines, so its line
set does not change. Then rank the whole pool again, one id per line combo, with the two rules most agents use.

Pool: my round-1 / round-2 / round-4 captures (authors' own code). Left out because they read rows after T: C41, C48,
C57, C58, C60, C61, C62. Lines-only candidates (no ws60r) are left out of the '+T' step (the part reads ws60r).
O1: events (lower table) -> gaps with a wrong (1min + 3min) -> m17 (lower table)
O2: events (lower table) -> gaps with a wrong (1min + 3min) -> lead17 (lower table)
Run: python3 -B r4_pool.py > r4_pool.txt
"""
import glob
import io
import json
import sys

sys.dont_write_bytecode = True
ME = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06'
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ME)
import r1_score as S  # noqa: E402

sys.path.insert(1, ROOT + '/agent10')
_o = sys.stdout; sys.stdout = io.StringIO()
import h10  # noqa: E402
import h10x as X  # noqa: E402
import h10y as Y  # noqa: E402
sys.stdout = _o
T = ('1min', '3min')


def load(pat):
    P = {}
    for f in sorted(glob.glob(pat)):
        P.update(json.load(open(f)))
    for c in P:
        for k in list(P[c]):
            P[c][k] = [tuple(x) for x in P[c][k]]
    return P


P = load(ME + '/r1/preds_*.json')
P.update(load(ME + '/r2/preds_*.json'))
P.update(load(ME + '/r4/preds_*.json'))   # fresh members overwrite
U = lambda *m: {k: sorted({tuple(p) for x in m for p in x[k]}) for k in T}  # noqa: E731
P['C54'] = U(P['C1'], P['C16'], P['C41c'])
P['C55'] = U(P['C1'], P['C41c'])
P['C78'] = U(P['C54'], P['T52'])
P['C79'] = U(P['C65'], P['T4'])

A5 = 'ws3r ws10r ws15r ws30r ws60r'
SIX = 'ws3r ws5r ws10r ws15r ws30r ws60r'
LS = {}
for c in ('C1', 'C2', 'C3', 'C5', 'C52', 'C55', 'C64', 'C65', 'C79'):
    LS[c] = A5
for c in ('C11', 'C16', 'C38', 'C46', 'C51', 'C53', 'C54', 'C63', 'C78'):
    LS[c] = SIX
for c in ('C6', 'C7', 'C8', 'C10', 'C12'):
    LS[c] = 'ws3r ws15r ws30r ws60r'
for c in ('C4', 'C9', 'C14', 'C36', 'C56', 'C59'):
    LS[c] = 'ws3r ws60r'
for c in ('C13', 'C18'):
    LS[c] = 'ws3r ws30r ws60r'
for c in ('C27', 'C28', 'C30', 'C37'):
    LS[c] = 'ws10r ws30r ws60r'
LS.update({'C15': 'ws5r ws15r ws30r ws60r', 'C17': 'ws3r ws5r ws30r ws60r', 'C19': 'ws3r ws5r ws60r',
           'C20': 'ws5r ws30r ws60r', 'C26': 'ws10r ws60r', 'C29': 'ws10r ws15r ws30r ws60r', 'C39': 'ws5r ws60r',
           'C40': 'ws3r ws10r ws30r ws60r', 'C47': 'ws3r ws5r ws10r ws60r', 'C49': 'ws3r ws5r ws10r ws30r ws60r',
           'C50': 'ws5r ws60r'})

TURN = {}
for k in T:
    _o = sys.stdout; sys.stdout = io.StringIO()
    d = h10.load(k)
    sys.stdout = _o
    for ls in set(LS.values()):
        lines = tuple(x for x in ls.split() if x != 'ws60r')
        i, kk, r, v, l = Y.ex_rows(d, lines, rule='turn')
        m = X.beyond(d, i, kk)
        TURN.setdefault(ls, {})[k] = sorted({(str(d['ts_utc'][int(a)]), 'over77' if b == 1 else 'under23')
                                             for a, b in zip(i[m], kk[m])})

ST = {}
for c, ls in LS.items():
    ST[c] = {k: S.score(k, P[c][k]) for k in T}
    ST[c + '+T'] = {k: S.score(k, U(P[c], TURN[ls])[k]) for k in T}
for c in ST:
    for k in T:
        s = ST[c][k]
        s['lead17'] = sum(s['_lead1'].values()) / 17.0
        s['wg'] = s['gaps'] - s['clean']


def low(c, f):
    return min(ST[c][k][f] for k in T)


def kO1(c):
    return (-low(c, 'ev'), sum(ST[c][k]['wg'] for k in T), -round(low(c, 'm17'), 6), -low(c, 'lead17'))


def kO2(c):
    return (-low(c, 'ev'), sum(ST[c][k]['wg'] for k in T), -round(low(c, 'lead17'), 6), -max(ST[c][k]['lead17'] for k in T))


def top(kf, ids, n=8):
    best = {}
    for c in ids:
        ls = LS[c.replace('+T', '')]
        if ls not in best or kf(c) < kf(best[ls]):
            best[ls] = c
    return sorted(best.values(), key=kf)[:n]


raw = list(LS)
both = raw + [c + '+T' for c in raw]
print('## 1. Ranking, one id per line combo (raw pool, and the pool with every candidate also offered +T)')
print()
print('| rule | pool | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |')
print('|---|---|---|---|---|---|---|---|---|---|')
for name, kf in (('O1', kO1), ('O2', kO2)):
    for pn, pool in (('raw', raw), ('raw + T', both)):
        print('| %s | %s | %s |' % (name, pn, ' | '.join(top(kf, pool))))
print()
print('## 2. The leaders, raw and +T (lower = the lower of the two tables)')
print()
print('| id | lines | 1min C/P | 3min C/P | events lower | gaps with a wrong 1m + 3m | lead17 1m / 3m | m17 1m / 3m | '
      'median lead 1m / 3m |')
print('|---|---|---|---|---|---|---|---|---|')
show = []
for name, kf in (('O1', kO1), ('O2', kO2)):
    for c in top(kf, both, 10) + top(kf, raw, 10):
        for x in (c.replace('+T', ''), c.replace('+T', '') + '+T'):
            if x not in show:
                show.append(x)
for c in sorted(show, key=kO2):
    s1, s3 = ST[c]['1min'], ST[c]['3min']
    print('| %s | %s | %d/%d | %d/%d | %d | %d + %d | %.1f / %.1f | %.1f / %.1f | %s / %s |' % (
        c, LS[c.replace('+T', '')], s1['C'], s1['P'], s3['C'], s3['P'], low(c, 'ev'), s1['wg'], s3['wg'],
        s1['lead17'], s3['lead17'], s1['m17'], s3['m17'], s1['lead1'], s3['lead1']))

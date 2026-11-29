"""Chat round 5 (agent06): one construction for every slot.

U(X) = X OR the turn-rule fence part (agent10 h10y.ex_rows(d, lines, rule='turn', dp=10) filtered by h10x.beyond) on
ALL of X's own lines other than ws60r. No per-slot choice of turn lines is left.
Question: which round-4 id does U(X) give for each round-3 slot id X (C54, C65, C47, C56, C12)?
Also: is agent10's i52.gen (C78's part) the same rows as the turn part on ws3r ws5r ws10r, and is it inside C47?
Sources: r5/preds_*.json (fresh, r5_capture.py). The turn part on ws3r ws5r ws10r is built here from agent10's code.
Run: python3 -B r5_uniform.py > r5_uniform.txt
"""
import contextlib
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
with contextlib.redirect_stdout(io.StringIO()):
    import h10
    import h10x as X
    import h10y as Y
T = ('1min', '3min')
P = {}
for f in sorted(glob.glob(ME + '/r5/preds_*.json')):
    P.update(json.load(open(f)))
for c in P:
    for k in list(P[c]):
        P[c][k] = [tuple(x) for x in P[c][k]]


def U(*m):
    return {k: sorted({tuple(p) for x in m for p in x[k]}) for k in T}


def win(k, L):
    t = S.table(k)
    return {(s, kk) for s, kk in L if s in t['row'] and t['d']['in_window'][t['row'][s]]}


KIND = {1: 'over77', -1: 'under23'}
T3L = {}
for k in T:
    with contextlib.redirect_stdout(io.StringIO()):
        d = h10.load(k)
    i, kk, r, v, l = Y.ex_rows(d, ('ws3r', 'ws5r', 'ws10r'), rule='turn')
    m = X.beyond(d, i, kk)
    T3L[k] = sorted({(str(d['ts_utc'][int(a)]), KIND[int(b)]) for a, b in zip(i[m], kk[m])})
P['T355'] = T3L
print('X.FAST =', X.FAST)
print()
print('| check | 1min | 3min |')
print('|---|---|---|')
print('| turn part on ws3r ws5r ws10r (ex_rows) = i52.gen (T52), pairs in the window | %s | %s |' % tuple(
    '%d vs %d, %s' % (len(win(k, P['T355'][k])), len(win(k, P['T52'][k])),
                      'same' if win(k, P['T355'][k]) == win(k, P['T52'][k]) else 'DIFFERENT') for k in T))
print('| T52 pairs inside C47 | %s | %s |' % tuple(
    '%d of %d' % (len(win(k, P['T52'][k]) & win(k, P['C47'][k])), len(win(k, P['T52'][k]))) for k in T))
print('| T52 pairs inside T5 | %s | %s |' % tuple(
    '%d of %d' % (len(win(k, P['T52'][k]) & win(k, P['T5'][k])), len(win(k, P['T52'][k]))) for k in T))

C54 = U(P['C1'], P['C16'], P['C41c'])
SLOTS = (('C54', C54, 'ws3r ws5r ws10r ws15r ws30r', 'T5'), ('C65', P['C65'], 'ws3r ws10r ws15r ws30r', 'T4'),
         ('C47', P['C47'], 'ws3r ws5r ws10r', 'T52'), ('C56', P['C56'], 'ws3r', 'T1'),
         ('C12', P['C12'], 'ws3r ws15r ws30r', 'T3a'))
IDS = {'C80': U(C54, P['T5']), 'C78': U(C54, P['T52']), 'C79': U(P['C65'], P['T4']), 'C47': P['C47'],
       'C81': U(P['C56'], P['T1']), 'C82': U(P['C12'], P['T3a']), 'C89': U(P['C12'], P['T1'])}
print()
print('| slot id X | X\'s lines other than ws60r | U(X) 1min C/P | U(X) 3min C/P | events | lead17 1m / 3m | wrong gaps 1m + 3m | U(X) has the same rows as |')
print('|---|---|---|---|---|---|---|---|')
for name, Xr, lines, tp in SLOTS:
    u = U(Xr, P[tp])
    s = {k: S.score(k, u[k]) for k in T}
    l17 = {k: sum(s[k]['_lead1'].values()) / 17.0 for k in T}
    same = [c for c, L in IDS.items() if all(win(k, L[k]) == win(k, u[k]) for k in T)]
    print('| %s | %s | %d/%d | %d/%d | %d / %d | %.1f / %.1f | %d | %s |' % (
        name, lines, s['1min']['C'], s['1min']['P'], s['3min']['C'], s['3min']['P'], s['1min']['ev'], s['3min']['ev'],
        l17['1min'], l17['3min'], sum(s[k]['gaps'] - s[k]['clean'] for k in T), ', '.join(same) or '-'))

"""Chat round 2 (agent04): the round-1 gate on the round-2 pool, on BOTH tables: >= 15 predictions, >= 9 events called,
>= 5 of 7 days held (level base from the author's base rows; C59 / C56 use C48's base rows), and m17 above the
event-order control at its own rows (alt@rows: the same rows, each kind replaced by the opposite of the last
ws60r-to-oob; rows before the first event keep their kind). Run: python3 -B gate2.py"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1')); sys.path.insert(0, HERE)
import io
_o = sys.stdout; sys.stdout = io.StringIO()
import ctrl2 as X
sys.stdout = _o
import score as S
import score2 as S2
POOL = ['C1', 'C11', 'C12', 'C13', 'C46', 'C47', 'C51', 'C52', 'C53', 'C54', 'C55', 'C59', 'C61c', 'C60c', 'C58c']
print('| id | table | C/P | called | m17 | alt@rows m17 | days held | level base | gate |')
print('|---|---|---|---|---|---|---|---|---|')
for c in POOL:
    G = S2.g(c); ok = True; rows = []
    for k in ('1min', '3min'):
        s = S.score(k, G[k], G['b' + k]); a = S.score(k, X.alt(k, G[k]), G['b' + k])
        g = s['P'] >= 15 and s['called'] >= 9 and s['held'] >= 5 and s['m17'] > a['m17']
        ok &= g
        rows.append((k, s, a))
    for k, s, a in rows:
        print('| %s | %s | %d/%d | %d/17 | %.1f | %.1f | %d/7 | %.3f | %s |' % (c, k, s['C'], s['P'], s['called'], s['m17'], a['m17'], s['held'], s['lvl'], 'pass' if ok else 'out'))

"""Chat round 2: how much of each candidate's m17 rests on the one row 2026-09-28 18:48:00 over77 (C41c's call in gap 2).
Each candidate is rescored with that (row, kind) removed. Run: python3 -B r2_onerow.py > r2_onerow.txt"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06')
import r2_score as R, r1_score as S
P = R.load()
X = ('2026-09-28 18:48:00', 'over77')
print('| id | table | m17 | gap-2 stable lead | m17 without the 18:48:00 row | gap-2 lead without it | C/P without it |')
print('|---|---|---|---|---|---|---|')
for c in ('C54', 'N61c', 'C55', 'N62c', 'C53', 'C51', 'C52'):
    for k in R.T:
        a = S.score(k, P[c][k]); b = S.score(k, [p for p in P[c][k] if tuple(p) != X])
        print('| %s | %s | %.1f | %s | %.1f | %s | %d/%d |' % (c, k, a['m17'], a['_stab'].get(2, '-'), b['m17'], b['_stab'].get(2, '-'), b['C'], b['P']))

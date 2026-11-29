"""round 4: mean shortfall from the gap length (gap length minus the earliest-correct lead, min) on the 15 events where
the ws60r-only fence control calls at the full gap (every event but #0 2026-09-28 03:00:00 and #2 2026-09-29 08:00:00),
with the leads on #0 and #2 beside it. FIX = C78 + C23 + C53 + T5. Read only; prints markdown. python3 -B short4.py"""
import sys
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r4')
import score4 as S4
S = S4.S
S4.SETS['FIX'] = ['C1', 'C16', 'C41c', 'T52', 'r1:C23', 'A03NEW1', 'T5']
S4.TRIG['FIX'] = S4.L5
print('| id | table | mean gap length (17) | mean shortfall on the 15 events | lead on #0 | lead on #2 | lead17 |')
print('|---|---|---|---|---|---|---|')
for c in ('C54', 'C78', 'FIX', 'C65', 'C79', 'C47', 'C56', 'C12'):
    for k in ('1min', '3min'):
        d, ev, idx, evi, evk = S.get(k); st = S.STEP[k]; first = int(np.flatnonzero(d['in_window'])[0])
        gaps = [(evi[j] - (evi[j - 1] if j else first)) * st for j in range(17)]
        x = S4.run(c, k); lf = x['per_event']
        sf = [gaps[j] - lf.get(j, 0) for j in range(17) if j not in (0, 2)]
        print('| %s | %s | %.1f | %.1f | %d | %d | %.1f |' % (c, k, np.mean(gaps), np.mean(sf), lf.get(0, 0), lf.get(2, 0), x['lead17']))

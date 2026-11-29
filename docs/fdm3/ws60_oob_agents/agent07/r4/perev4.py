"""round 4: per-event earliest-correct lead (min) of C54, C78, U2, C65, C79, C47, and of the ws60r-only fence control
(every in-window row with ws60r < 23 -> over77, ws60r > 77 -> under23), with the gap length (the first in-window row
after the previous event; the longest lead any rule can have). Read only; prints markdown. python3 -B perev4.py"""
import sys
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r4')
import score4 as S4
S = S4.S
IDS = ['C54', 'C78', 'U2', 'C65', 'C79', 'C47']
for k in ('1min', '3min'):
    d, ev, idx, evi, evk = S.get(k)
    st = S.STEP[k]; w = d['ws60r']; first = int(np.flatnonzero(d['in_window'])[0])
    ctl = [(i, 'over77') for i in range(len(w)) if d['in_window'][i] and w[i] < 23] + \
          [(i, 'under23') for i in range(len(w)) if d['in_window'][i] and w[i] > 77]
    rc = S.score(k, ctl, sub=False)
    R = {c: S4.run(c, k) for c in IDS}
    print('\n%s\n' % k)
    print('| # | event | kind | gap length | ' + ' | '.join(IDS) + ' | fence control (earliest correct / called) |')
    print('|---|---|---|---|' + '---|' * len(IDS) + '---|')
    tot = {c: 0.0 for c in IDS}
    for j in range(len(evi)):
        gap = (evi[j] - (evi[j - 1] if j else first)) * st
        cells = []
        for c in IDS:
            v = R[c]['per_event'].get(j, 0); tot[c] += v; cells.append('%.0f' % v)
        print('| %d | %s | %s | %d | %s | %s / %s |' % (j, d['ts_utc'][evi[j]], evk[j], gap, ' | '.join(cells),
              '%.0f' % rc['per_event_lead_first'].get(j, 0), '%.0f' % rc['per_event_called'].get(j, 0)))
    gaps = [(evi[j] - (evi[j - 1] if j else first)) * st for j in range(len(evi))]
    print('| mean17 | | | %.1f | %s | %.1f / %.1f |' % (np.mean(gaps), ' | '.join('%.1f' % (tot[c] / 17) for c in IDS),
          np.mean([rc['per_event_lead_first'].get(j, 0) for j in range(17)]),
          np.mean([rc['per_event_called'].get(j, 0) for j in range(17)])))
    print('fence control C/P %d/%d, events %d, gaps with a wrong %d' % (rc['C'], rc['P'], rc['ev'], rc['dirty']))

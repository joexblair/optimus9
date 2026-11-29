"""round 5: the calls C80 adds to C78 (the turn part on ws15r and ws30r, i.e. T5 rows not in C78), per dp: how many,
how many correct, which lines, and on how many events one of them is the earliest correct call of C80. Read only.
python3 -B extra5.py"""
import sys
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r5')
import score5 as S5
S = S5.S
print('| dp | table | calls in C80 not in C78 | correct | gaps holding one | events where one is C80\'s earliest correct call | lead there C78 -> C80 (min) |')
print('|---|---|---|---|---|---|---|')
for dp in (5.0, 7.5, 10.0, 12.5, 15.0, 20.0):
    for k in ('1min', '3min'):
        d, ev, idx, evi, evk = S.get(k)
        st = S.STEP[k]
        a = set(S5.preds('C80', k, dp)); b = set(S5.preds('C78', k, dp))
        ex = sorted(p for p in a - b if d['in_window'][p[0]] and np.searchsorted(evi, p[0], side='right') < len(evi))
        ok = 0; gaps = set()
        for i, kd in ex:
            j = int(np.searchsorted(evi, i, side='right')); ok += evk[j] == kd; gaps.add(j)
        ra = S5.run('C80', k, dp, with_base=False)['per_event']; rb = S5.run('C78', k, dp, with_base=False)['per_event']
        diff = [(j, rb[j], ra[j]) for j in range(17) if ra[j] != rb[j]]
        print('| %g | %s | %d | %d | %d | %d | %s |' % (dp, k, len(ex), ok, len(gaps), len(diff),
              '; '.join('%s %g -> %g' % (str(d['ts_utc'][evi[j]]), x, y) for j, x, y in diff) or '-'))

"""idea 14: a deep ws15r extremum (lb2h, trough <= 20 / peak >= 80) predicts when ws30r is also deep inside the same 2 h lookback (ws30r min <= 20 / max >= 80 over [T-2h, T])."""
import h, numpy as np
def pred(d):
    x = d['ws30r']; LB = d['LB']; out = []
    for e in h.extrema(d, 'ws15r', 'lb2h'):
        T = e['known']; seg = x[max(0, T - LB):T + 1]
        if e['kind'] == 'trough' and e['val'] <= 20 and seg.min() <= 20: out.append((T, 'over77'))
        if e['kind'] == 'peak' and e['val'] >= 80 and seg.max() >= 80: out.append((T, 'under23'))
    return out
base = lambda d: h.allext(d, 'ws15r', 'lb2h')
h.run(14, 'A deep ws15r extremum predicts the ws60r-to-oob when ws30r is also deep inside the same 2 h lookback.', ['ws15r', 'ws30r'],
      'lb2h on ws15r (idea 12); ws30r read as its min / max over the 2 h lookback [T-2h, T] at the ws15r known row T',
      'ws15r trough <= 20 AND ws30r min over [T-2h, T] <= 20 -> over77; ws15r peak >= 80 AND ws30r max over [T-2h, T] >= 80 -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea14.py', pred, base, h.std_yes, show_days=True)

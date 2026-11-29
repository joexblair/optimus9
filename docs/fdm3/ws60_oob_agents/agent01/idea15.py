"""idea 15: deep ws10r extremum (lb2h, <=20 / >=80) with ws30r deep inside the same 2 h lookback, kept only when it predicts the kind opposite to the last ws60r-to-oob."""
import h
def deep2(d, trig, other, thr=20):
    x = d[other]; LB = d['LB']; out = []
    for e in h.extrema(d, trig, 'lb2h'):
        T = e['known']; seg = x[max(0, T - LB):T + 1]
        if e['kind'] == 'trough' and e['val'] <= thr and seg.min() <= thr: out.append((T, 'over77'))
        if e['kind'] == 'peak' and e['val'] >= 100 - thr and seg.max() >= 100 - thr: out.append((T, 'under23'))
    return out
pred = lambda d: h.rev_only(d, deep2(d, 'ws10r', 'ws30r'))
base = lambda d: h.rev_only(d, h.allext(d, 'ws10r', 'lb2h'))
if __name__ == '__main__':
    h.run(15, 'A deep ws10r extremum with ws30r also deep in the same 2 h lookback predicts the ws60r-to-oob of the kind opposite to the last one.', ['ws10r', 'ws30r'],
          'lb2h on ws10r; ws30r read as its min / max over [T-2h, T] at the ws10r known row T; the last ws60r-to-oob is the last event at or before T',
          'ws10r trough <= 20 AND ws30r min [T-2h, T] <= 20 AND the last ws60r-to-oob was under23 -> over77; peaks mirrored (>= 80, last was over77) -> under23; lasts until the next ws60r-to-oob',
          'base = all ws10r lb2h extrema opposite to the last event; on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea15.py', pred, base, h.std_yes, show_days=True)

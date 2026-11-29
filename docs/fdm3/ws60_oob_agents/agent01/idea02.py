"""idea 2: a ws30r extremum predicts the ws60r-to-oob only when ws60r at the known row is on the event's half (> 50 for a trough, < 50 for a peak)."""
import h
L = 'ws30r'
def E(d): return h.extrema(d, L, 'xback')
def pred(d):
    w = d['ws60r']
    return [(e['known'], h.pk(e)) for e in E(d) if (e['kind'] == 'trough' and w[e['known']] > 50) or (e['kind'] == 'peak' and w[e['known']] < 50)]
def base(d): return [(e['known'], h.pk(e)) for e in E(d)]
h.run(2, 'A ws30r extremum predicts the ws60r-to-oob when ws60r at the known row sits on the side of 50 nearest the event (trough with ws60r > 50 -> over77, peak with ws60r < 50 -> under23).', [L, 'ws60r'],
      'xback (as idea 1)', 'ws30r trough with ws60r[T] > 50 predicts over77; ws30r peak with ws60r[T] < 50 predicts under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea02.py', pred, base, h.std_yes, show_days=True)

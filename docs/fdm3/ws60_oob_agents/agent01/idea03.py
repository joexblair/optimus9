"""idea 3: a deep ws30r extremum (trough <= 20 / peak >= 80, xback) predicts the ws60r-to-oob when ws60r at the known row is inside 23..77."""
import h
L = 'ws30r'
def E(d): return h.extrema(d, L, 'xback')
def pred(d):
    w = d['ws60r']
    return [(e['known'], h.pk(e)) for e in E(d) if 23 <= w[e['known']] <= 77 and ((e['kind'] == 'trough' and e['val'] <= 20) or (e['kind'] == 'peak' and e['val'] >= 80))]
def base(d): return [(e['known'], h.pk(e)) for e in E(d)]
h.run(3, 'A deep ws30r extremum (trough <= 20 / peak >= 80) predicts the ws60r-to-oob when ws60r at the known row is inside 23..77.', [L, 'ws60r'],
      'xback (as idea 1)', 'ws30r trough <= 20 with 23 <= ws60r[T] <= 77 predicts over77; ws30r peak >= 80 with 23 <= ws60r[T] <= 77 predicts under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea03.py', pred, base, h.std_yes, show_days=True)

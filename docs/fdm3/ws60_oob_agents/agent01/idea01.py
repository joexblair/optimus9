"""idea 1: a deep ws30r extremum (trough <= 20 / peak >= 80, rule xback) predicts the ws60r-to-oob."""
import h
L = 'ws30r'
def E(d): return h.extrema(d, L, 'xback')
def pred(d): return [(e['known'], h.pk(e)) for e in E(d) if (e['kind'] == 'trough' and e['val'] <= 20) or (e['kind'] == 'peak' and e['val'] >= 80)]
def base(d): return [(e['known'], h.pk(e)) for e in E(d)]
h.run(1, 'A deep ws30r extremum predicts the ws60r-to-oob: trough <= 20 -> over77, peak >= 80 -> under23.', [L],
      'xback: after a cross under 50 the trough is the min of the 2 h lookback [T-2h, T] (rows after the last peak), KNOWN at row T where the line crosses back over 50; peak mirrored; a new row each time',
      'ws30r trough val <= 20 predicts over77; ws30r peak val >= 80 predicts under23; the prediction lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea01.py', pred, base, h.std_yes, show_days=True)

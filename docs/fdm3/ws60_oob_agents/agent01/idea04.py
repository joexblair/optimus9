"""idea 4: a ws30r trough that sits ABOVE ws60r (trough val > ws60r on the trough's row) predicts over77; a peak below ws60r predicts under23."""
import h
L = 'ws30r'
def E(d): return h.extrema(d, L, 'xback')
def pred(d):
    w = d['ws60r']
    return [(e['known'], h.pk(e)) for e in E(d) if (e['kind'] == 'trough' and e['val'] > w[e['at']]) or (e['kind'] == 'peak' and e['val'] < w[e['at']])]
def base(d): return [(e['known'], h.pk(e)) for e in E(d)]
h.run(4, 'A ws30r trough that sits above ws60r on its own row predicts over77; a ws30r peak below ws60r on its row predicts under23.', [L, 'ws60r'],
      'xback (as idea 1)', 'ws30r trough val > ws60r[trough row] predicts over77; ws30r peak val < ws60r[peak row] predicts under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea04.py', pred, base, h.std_yes, show_days=True)

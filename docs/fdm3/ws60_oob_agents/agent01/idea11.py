"""idea 11: a ws15r extremum at least 20 points beyond ws60r on its own row predicts the ws60r-to-oob."""
import h
G = 20.0
def gap(d, e):
    w = d['ws60r'][e['at']]
    return (w - e['val']) if e['kind'] == 'trough' else (e['val'] - w)
pred = lambda d: [(e['known'], h.pk(e)) for e in h.extrema(d, 'ws15r', 'xback') if gap(d, e) >= G]
base = lambda d: h.allext(d, 'ws15r')
h.run(11, 'A ws15r extremum at least 20 points beyond ws60r on its own row predicts the ws60r-to-oob.', ['ws15r', 'ws60r'],
      'xback on ws15r', 'ws15r trough with ws60r[trough row] - trough >= 20 -> over77; peak with peak - ws60r[peak row] >= 20 -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea11.py', pred, base, h.std_yes, show_days=True)

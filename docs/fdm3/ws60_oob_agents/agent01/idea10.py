"""idea 10: a ws10r extremum beyond ws60r on its own row (trough below / peak above) predicts the ws60r-to-oob."""
import h
pred = lambda d: [(e['known'], h.pk(e)) for e in h.extrema(d, 'ws10r', 'xback') if h.beyond60(d, e)]
base = lambda d: h.allext(d, 'ws10r')
h.run(10, 'A ws10r extremum beyond ws60r on its own row predicts the ws60r-to-oob (trough below ws60r -> over77, peak above -> under23).', ['ws10r', 'ws60r'],
      'xback on ws10r', 'ws10r trough val < ws60r[trough row] -> over77; ws10r peak val > ws60r[peak row] -> under23; lasts until the next ws60r-to-oob',
      'on both tables: precision >= base + 0.10, held on >= 5 of 7 days, >= 10 predictions', 'idea10.py', pred, base, h.std_yes, show_days=True)

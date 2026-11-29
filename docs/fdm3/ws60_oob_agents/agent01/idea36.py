"""idea 36: idea 27 with depth: the ws3r trough is under 23 (peak over 77)."""
import h, h2
f = lambda d, e, T: e['val'] < 23 if e['kind'] == 'trough' else e['val'] > 77
pred = lambda d: h2.far_half(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f))
base = lambda d: h.allext(d, 'ws3r')
h2.run(36, 'Idea 27 with depth: the ws3r trough under 23 (the ws3r peak over 77).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; last = last KNOWN at or before T; depth = the ws3r extremum value',
       'ws3r trough < 23 AND ws10r, ws15r, ws30r last troughs AND ws60r[T] < 50 -> over77; peaks mirrored (ws3r peak > 77, ws60r[T] > 50) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision > idea 27 (0.944 / 0.930) AND events predicted >= 14, on both tables',
       'idea36.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': 0.944, '3min': 0.930}, 14), show_days=False)

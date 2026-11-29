"""idea 60: idea 59 with all three agreeing lines (ws10r, ws15r, ws30r) above ws60r at the known row (below for a peak)."""
import h, h2, h3
def f(d, e, T):
    w = d['ws60r'][T]
    v = [d[L][T] for L in ('ws10r', 'ws15r', 'ws30r')]
    return all(x > w for x in v) if e['kind'] == 'trough' else all(x < w for x in v)
pred = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=f)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(60, 'Idea 29 with ws10r, ws15r and ws30r all above ws60r at the known row for a trough (all below for a peak); no fence and no last event.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; last = last KNOWN at or before T',
       'ws3r trough AND ws10r, ws15r, ws30r last troughs AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision > idea 59 (0.871 / 0.831) AND events predicted >= 15, on both tables',
       'idea60.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': .871, '3min': .831}, 15), show_days=True)
h3.by_kind(r)

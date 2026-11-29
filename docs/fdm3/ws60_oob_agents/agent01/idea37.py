"""idea 37: idea 27 with depth on the agreeing lines: at least one of ws10r, ws15r, ws30r has its last trough under 23 (peak over 77)."""
import h, h2
def mk(d):
    O = {L: h.extrema(d, L) for L in ('ws10r', 'ws15r', 'ws30r')}
    def f(d, e, T):
        v = [h.last_ext(O[L], T)['val'] for L in O]
        return min(v) < 23 if e['kind'] == 'trough' else max(v) > 77
    return f
pred = lambda d: h2.far_half(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=mk(d)))
base = lambda d: h.allext(d, 'ws3r')
h2.run(37, 'Idea 27 with depth on the agreeing lines: the deepest of the ws10r, ws15r, ws30r last troughs is under 23 (highest last peak over 77).',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; last = last KNOWN at or before T; depth = min of the three last trough values (max of the peaks)',
       'idea 27 AND min(ws10r, ws15r, ws30r last trough) < 23 -> over77; peaks mirrored (max last peak > 77) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision > idea 27 (0.944 / 0.930) AND events predicted >= 14, on both tables',
       'idea37.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': 0.944, '3min': 0.930}, 14), show_days=False)

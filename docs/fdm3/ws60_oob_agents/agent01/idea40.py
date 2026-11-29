"""idea 40: idea 27 inside the band: fired only while ws60r is between the fence and 50 (23 <= ws60r < 50 for a trough,
50 < ws60r <= 77 for a peak), scored against the in-band base (all ws3r extrema in the same band)."""
import h, h2
def band(d, P):
    w = d['ws60r']
    return [(t, k) for t, k in P if (k == 'over77' and 23 <= w[t] < 50) or (k == 'under23' and 50 < w[t] <= 77)]
pred = lambda d: band(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r']))
base = lambda d: h.allext(d, 'ws3r')
base_in = lambda d: band(d, h.allext(d, 'ws3r'))
h2.run(40, 'Idea 27 only while ws60r is inside the band between the fence and 50 (23..50 for a trough, 50..77 for a peak), against the in-band base.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; last = last KNOWN at or before T',
       'ws3r trough AND ws10r, ws15r, ws30r last troughs AND 23 <= ws60r[T] < 50 -> over77; peaks mirrored (50 < ws60r[T] <= 77) -> under23; lasts until the next ws60r-to-oob',
       'against base_inband (ws3r extrema with ws60r in the same band, cells at level): precision >= base_inband + 0.10, held vs it >= 5 of 7, >= 10 predictions, on both tables',
       'idea40.py', pred, base, yes_fn=h2.yes_b2, show_days=True, base2_fn=base_in, base2_name='base_inband')

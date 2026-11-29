"""idea 76: idea 62 (positioning) AND ws60r's last post-jump direction on a SECOND reading of the seam jump: ws60r at the
last row read <= 10 min after the 60-min seam minus ws60r at the first row read >= 5 min after it (1min hh:05 -> hh:09,
3min hh:06 -> hh:09), KNOWN at hh:09. Up for a trough-call, down for a peak-call. Idea 65 used hh:00 -> hh:09."""
import h, h2, h3, h5
def pred(d):
    li = h5.last_dir(d, 'ws60r', 60, 5, 10)
    return [(t, k) for t, k in h.allext(d, 'ws3r') if h5.pos(d, t, k) and ((k == 'over77' and li[t] > 0) or (k == 'under23' and li[t] < 0))]
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(76, 'Idea 62 (ws10r, ws15r, ws30r on the far side of ws60r at T) AND ws60r\'s last post-jump direction read from minute 5 to minute 10 after the 60-min seam: up for a trough, down for a peak.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r; values at T; ws60r direction = ws60r[last row read <= 10 min after the hh:00 seam] - ws60r[first row read >= 5 min after it], KNOWN at that last row; the last direction known at or before T (0 = no call)',
       'ws3r trough AND min(ws10r, ws15r, ws30r)[T] > ws60r[T] AND last ws60r direction > 0 -> over77; peaks mirrored (direction < 0) -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= idea 62 + 0.03 (0.880 / 0.852) AND events predicted >= 15, on both tables',
       'idea76.py', pred, base, yes_fn=lambda r: h2.yes_beat(r, {'1min': .879, '3min': .851}, 15), show_days=True)
h3.by_kind(r)

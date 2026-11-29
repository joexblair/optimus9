"""idea 55: idea 52 with ws30r and ws15r troughs / peaks known by the seam jump (HIS 1129): the first post-jump read
(9 minutes after the line's own seam) whose direction is up while the line is under 50 (down while over 50)."""
import h, h2, h3
def pred(d):
    A = h.extrema(d, 'ws3r')
    O = [h3.seamturn(d, 'ws30r', 30), h3.seamturn(d, 'ws15r', 15), h.extrema(d, 'ws10r')]
    out = []
    for e in A:
        T = e['known']
        if all((f := h.last_ext(B, T)) and f['kind'] == e['kind'] for B in O):
            out.append((T, h.pk(e)))
    return h3.opp_last(d, out)
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(55, 'Idea 52 with the ws30r and ws15r extrema known at the first post-jump read whose direction turns (seam jump), ws10r and ws3r on xback.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'ws3r, ws10r xback; ws30r / ws15r seamturn: after the cross under 50 the trough is KNOWN at the first row 9 min after a 30-min / 15-min seam where L[seam+9] - L[seam first row] > 0 while L < 50 (else at the cross back over 50); min of the 2 h lookback after the last peak; peak mirrored',
       'ws3r trough AND ws10r, ws15r, ws30r last troughs AND the last ws60r-to-oob is an under23 -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.97 AND median lead > idea 52 (295 / 297) AND events predicted >= 15, on both tables',
       'idea55.py', pred, base, yes_fn=lambda r: h2.yes_lead(r, 0.97, {'1min': 295, '3min': 297}, 15))
h3.by_kind(r)

"""idea 54: idea 39 (any ws3r extremum while ws60r is beyond the fence) OR idea 52 (opposite of the last event AND the
ws10r, ws15r, ws30r confluence)."""
import h, h2, h3
def pred(d):
    w = d['ws60r']
    oob = [(t, k) for t, k in h.allext(d, 'ws3r') if (k == 'over77' and w[t] < 23) or (k == 'under23' and w[t] > 77)]
    return oob + h3.opp_last(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r']))
base = lambda d: h.allext(d, 'ws3r')
r = h2.run(54, 'Two parts on the ws3r extremum: while ws60r is beyond the fence any ws3r trough / peak; otherwise opposite to the last ws60r-to-oob with ws10r, ws15r, ws30r last the same kind.',
       ['ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
       'xback on ws3r, ws10r, ws15r, ws30r; last = last KNOWN at or before T',
       '(ws3r trough AND ws60r[T] < 23) OR (ws3r trough AND last event under23 AND ws10r, ws15r, ws30r last troughs) -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
       'default AND precision >= 0.99 AND events predicted >= 15 AND median lead >= 500, on both tables',
       'idea54.py', pred, base, yes_fn=lambda r: h2.std_yes(r) and all(r[k][0]['precision'] >= 0.99 and r[k][0]['events_predicted'] >= 15 and r[k][0]['median_lead_min'] >= 500 for k in r), show_days=True)
h3.by_kind(r)

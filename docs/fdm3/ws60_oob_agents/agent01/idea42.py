"""idea 42: x-axis positioning: a ws3r trough inside the band whose row comes after ws60r's own 2 h low (ws60r's low sits
earlier on the x axis than the ws3r trough); peak mirrored. No other line."""
import h, h2
def pred(d):
    out = []
    for e in h.extrema(d, 'ws3r'):
        T = e['known']
        if h2.w60_ext_row(d, T, e['kind']) < e['at']:
            out.append((T, h.pk(e)))
    return h2.band(d, out)
base = lambda d: h.allext(d, 'ws3r')
base_in = lambda d: h2.band(d, h.allext(d, 'ws3r'))
h2.run(42, 'A ws3r trough inside the band whose row is later on the x axis than ws60r\'s own 2 h low (peak mirrored with the 2 h high).',
       ['ws3r', 'ws60r'],
       'ws3r xback (trough known at the cross back over 50); ws60r 2 h low = min of ws60r over [T-2h, T], its last row on ties',
       'ws3r trough AND row(ws60r 2 h low over [T-2h, T]) < row(ws3r trough) AND 23 <= ws60r[T] < 50 -> over77; peaks mirrored (2 h high, 50 < ws60r[T] <= 77) -> under23; lasts until the next ws60r-to-oob',
       'yes_b2 (precision >= base_inband + 0.10, held vs it >= 5 of 7, >= 10 predictions) on both tables',
       'idea42.py', pred, base, yes_fn=h2.yes_b2, base2_fn=base_in, base2_name='base_inband', show_days=True)

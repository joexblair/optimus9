import common as C, h9, s3, s4, idea62, idea68
E = {'n': 85, 'idea': 'more row lines under idea 81: ws5r extrema added as rows (like the ws3r rows, each must agree with the last ws10r stretch extremum), every row also needing the last ws15r stretch extremum to be the same kind; can ws5r rows reach the 3min misses (09-29 18:09, 09-30 22:00)',
     'lines': ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws5r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'ws30r on the side at k, side age in (30, 240] min, deep 2h-lookback ws30r start <= 35 / >= 65; rows = ws10r extrema, and ws3r / ws5r extrema agreeing with the last ws10r stretch extremum; every row also needs the last ws15r stretch extremum to be the same kind. Trough -> over77, peak -> under23. Base: every ws3r, ws5r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.95 on both tables AND events_predicted >= 16 (1min) and >= 15 (3min) AND median lead >= 260 min on both tables', 'script': 'agent09/idea85.py'}
def mk(lines=('ws3r', 'ws5r', 'ws10r'), lo=30, maxage=240):
    def f(d):
        g = C.both_and(s3.g47(d, 35, maxage), idea62.gmin(d, lo))
        X15 = h9.both(h9.ext_stretch, d['ws15r'])
        out = []
        for k, kd in s4.mk_agree(d, g, lines):
            q = h9.last_ext_before(X15, k)
            if q is not None and q['kind'] == kd:
                out.append((k, kd))
        return out
    return f
f = mk()
b = lambda d: C.preds(C.ext2(d, None, ('ws3r', 'ws5r', 'ws10r')))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.95 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')) and o['1min'][0]['events_predicted'] >= 16 and o['3min'][0]['events_predicted'] >= 15)
    s3.show_ev('i85', f)

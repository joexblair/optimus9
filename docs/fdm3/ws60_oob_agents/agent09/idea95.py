import common as C, h9, s3, s4, idea62, idea87, idea89
E = {'n': 95, 'idea': 'idea 89 with ws5r in place of ws3r as the second row line (ws5r rows agree with the last ws10r stretch extremum; an under23 ws5r row needs its ws10r helper <= 120 min old): does the idea-89 structure hold with the next line up',
     'lines': ['ws5r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws5r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. ws30r seam step = x[r1] - x[r1 - 1] at each 30-min seam, known at r1. ws10r side age = minutes since ws10r last crossed 50.',
     'condition': 'ws30r on the side at k, side age in (30, 240] min, 2h-lookback ws30r start trough <= 35 / start peak >= 60; rows = ws10r extrema and ws5r extrema agreeing with the last ws10r stretch extremum; last ws15r stretch extremum the same kind; latest ws30r seam step not against the kind by more than M (6.25 / 6.32); an under23 ws5r row needs ws10r side age <= 120 min. Base: every ws5r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.97 on both tables AND events_predicted >= 15 of 17 on both tables AND median lead >= 260 min on both tables', 'script': 'agent09/idea95.py'}
def base(d):
    g = C.both_and(s3.g47(d, 35, 240, 40), idea62.gmin(d, 30))
    X15 = h9.both(h9.ext_stretch, d['ws15r'])
    out = []
    for k, kd in s4.mk_agree(d, g, ('ws5r', 'ws10r')):
        q = h9.last_ext_before(X15, k)
        if q is not None and q['kind'] == kd:
            out.append((k, kd))
    return out
f = idea89.mk(idea87.mk(base))
b = lambda d: C.preds(C.ext2(d, None, ('ws5r', 'ws10r')))
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.97 and o[k][0]['events_predicted'] >= 15 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')))
    s3.show_ev('i95', f)

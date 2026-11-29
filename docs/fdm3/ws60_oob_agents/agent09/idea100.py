import common as C, h9, s3, s4, idea68, idea80, idea87, idea89
E = {'n': 100, 'idea': 'fewer knobs: idea 98 with ONE depth for both kinds (2h-lookback ws30r start trough <= 35 / start peak >= 65, as idea 32) instead of the start peak >= 60; does the shallower peak depth carry an event in 98',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. Seam step of a line = x[r1] - x[r1 - 1] at each own-TF seam, known at r1. ws10r side age = minutes since ws10r last crossed 50.',
     'condition': 'idea 98 with the start peak >= 65: ws30r on the side at k, side age in (30, 240] min, start trough <= 35 / start peak >= 65; ws10r rows and ws3r rows agreeing with the last ws10r stretch extremum; under23 rows need the last ws15r stretch extremum to be a peak; latest ws30r and ws15r seam steps not against the kind by more than their median |step|; an under23 ws3r row needs ws10r side age <= 120 min. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.98 on both tables AND events_predicted >= 16 (1min) and >= 15 (3min) AND median lead >= 270 min on both tables', 'script': 'agent09/idea100.py'}
f = idea87.mk(idea87.mk(idea89.mk(idea80.mk(35))), 'ws15r')
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.98 and o[k][0]['median_lead_min'] >= 270 for k in ('1min', '3min')) and o['1min'][0]['events_predicted'] >= 16 and o['3min'][0]['events_predicted'] >= 15)
    s3.show_ev('i100', f)

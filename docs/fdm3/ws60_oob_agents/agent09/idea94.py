import common as C, h9, s3, s4, idea63, idea87, idea89
E = {'n': 94, 'idea': 'the two idea-89 blocks on idea 63 (the only entry with 16/17 events on both tables): the ws30r seam-step block (step against the kind by more than its median |step|) and the under23 ws3r helper-age rule (ws10r side age <= 120 min), with idea 63 otherwise unchanged (ws30r side age 60..240 min, start <= 35 / >= 65, no ws15r read)',
     'lines': ['ws3r', 'ws10r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r and ws10r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. ws30r seam step = x[r1] - x[r1 - 1] at each 30-min seam, known at r1. ws10r side age = minutes since ws10r last crossed 50.',
     'condition': 'idea 63 (ws30r on the side at k, side age in (60, 240] min, 2h-lookback ws30r start <= 35 / >= 65, ws10r extremum or ws3r extremum agreeing with the last ws10r stretch extremum) AND latest ws30r seam step not against the kind by more than M (6.25 / 6.32) AND an under23 ws3r row needs ws10r side age <= 120 min. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.95 on both tables AND events_predicted >= 16 of 17 on both tables AND median lead > idea 63 (236 min 1min / 235.5 min 3min)', 'script': 'agent09/idea94.py'}
f = idea89.mk(idea87.mk(idea63.f))
b = idea63.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.95 and o[k][0]['events_predicted'] >= 16 for k in ('1min', '3min')) and o['1min'][0]['median_lead_min'] > 236 and o['3min'][0]['median_lead_min'] > 235.5)
    s3.show_ev('i94', f)

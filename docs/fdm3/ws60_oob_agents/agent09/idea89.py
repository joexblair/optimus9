import common as C, h9, s3, s4, idea68, idea87
E = {'n': 89, 'idea': 'the idea-83 x-axis read on under23 only: in idea 87, an under23 ws3r row counts only when its ws10r helper peak was known within the 2h lookback (ws10r side age at k <= 120 min); over77 ws3r rows keep any helper age. Steering read before the yes_if: idea-87 ws3r rows with a helper older than 120 min are 6 over77 rows (all correct, incl. the 10-03 10:42 row that catches 10-03 14:00) and 2 under23 rows (09-30 00:18, 00:48, both fails) on each table; sitting 2 found over77 near-perfect and under23 carrying the fails',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. ws30r seam step = x[r1] - x[r1 - 1] at each 30-min seam, known at r1. ws10r side age = minutes since ws10r last crossed 50.',
     'condition': 'idea 87 (ws30r on the side at k, side age in (30, 240] min, 2h-lookback ws30r start trough <= 35 / start peak >= 60, ws10r rows and ws3r rows agreeing with the last ws10r stretch extremum, last ws15r stretch extremum the same kind, latest ws30r seam step not against the kind by more than its median |step|) AND an under23 ws3r row needs ws10r side age at k <= 120 min. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.97 on both tables AND events_predicted >= 16 (1min) and >= 15 (3min) AND median lead >= 260 min on both tables', 'script': 'agent09/idea89.py'}
def mk(base_f, maxa=120):
    def f(d):
        a10, _ = h9.side_age(d['ws10r']); m = h9.STEP_MIN[d['k']]
        R10 = {(z['k'], z['kind']) for z in h9.both(h9.ext_stretch, d['ws10r'])}
        return s4.filt(base_f(d), lambda k, kd: kd == 'over77' or (k, kd) in R10 or a10[k] * m <= maxa)
    return f
f = mk(idea87.f)
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.97 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')) and o['1min'][0]['events_predicted'] >= 16 and o['3min'][0]['events_predicted'] >= 15)
    s3.show_ev('i89', f)

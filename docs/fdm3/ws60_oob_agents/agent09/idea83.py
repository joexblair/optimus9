import common as C, h9, s3, s4, idea68, idea81
E = {'n': 83, 'idea': 'x-axis position of the ws3r row against its ws10r helper: in idea 81, a ws3r row counts only when the ws10r extremum it agrees with was known within the 2h lookback (ws10r side age at k <= 120 min). Steering read before the yes_if: idea-81 ws3r rows at ws10r side age > 120 min were 6/8 (1min) and 4/6 (3min); at <= 120 they were 41/41 and 30/30',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. ws10r side age = minutes since ws10r last crossed 50 (the row its last stretch extremum became known).',
     'condition': 'idea 81 (ws30r on the side at k, side age in (30, 240] min, deep 2h-lookback ws30r start <= 35 / >= 65, ws10r extremum or ws3r extremum agreeing with the last ws10r stretch extremum, last ws15r stretch extremum the same kind) AND a ws3r row needs ws10r side age at k <= 120 min. Trough -> over77, peak -> under23. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.97 on both tables AND events_predicted >= 16 (1min) and >= 14 (3min) AND median lead >= 260 min on both tables', 'script': 'agent09/idea83.py'}
def mk(base_f, maxa=120):
    def f(d):
        a10, _ = h9.side_age(d['ws10r']); m = h9.STEP_MIN[d['k']]
        R10 = {(z['k'], z['kind']) for z in h9.both(h9.ext_stretch, d['ws10r'])}
        return s4.filt(base_f(d), lambda k, kd: (k, kd) in R10 or a10[k] * m <= maxa)
    return f
f = mk(idea81.f)
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.97 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')) and o['1min'][0]['events_predicted'] >= 16 and o['3min'][0]['events_predicted'] >= 14)
    s3.show_ev('i83', f)

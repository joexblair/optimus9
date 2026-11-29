import common as C, h9, s3, s4, idea62
E = {'n': 80, 'idea': 'depth per kind, shallower for peaks: idea 73 with the 2h-lookback ws30r start peak >= 60 (instead of >= 65) for under23 rows; troughs keep <= 35. The 09-30 22:00 under23 has a start peak of 63 (sitting 2 note); the ws15r peak read of 73 guards the extra under23 rows',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross.',
     'condition': 'ws30r on the side at k, side age in (30, 240] min, 2h-lookback ws30r start trough <= 35 (over77) / start peak >= 60 (under23); rows = ws10r extrema and ws3r extrema agreeing with the last ws10r stretch extremum; under23 rows also need the last ws15r stretch extremum to be a peak. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.93 on both tables AND events_predicted > idea 73 (16 1min / 14 3min) on both tables', 'script': 'agent09/idea80.py'}
def mk(dpk=40, lo=30):
    def f(d):
        g = C.both_and(s3.g47(d, 35, 240, dpk), idea62.gmin(d, lo))
        X15 = h9.both(h9.ext_stretch, d['ws15r'])
        out = []
        for k, kd in s4.mk_agree(d, g):
            if kd == 'under23':
                q = h9.last_ext_before(X15, k)
                if q is None or q['ext'] != 'peak':
                    continue
            out.append((k, kd))
        return out
    return f
f = mk(40)
import idea68
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.93 for k in ('1min', '3min')) and o['1min'][0]['events_predicted'] > 16 and o['3min'][0]['events_predicted'] > 14)
    s3.show_ev('i80', f)

import common as C, h9, s3, s4, idea68, idea87, idea89, numpy as np
E = {'n': 91, 'idea': 'a ws10r extremum within one seam step of 50 is not a row: in idea 89, a ws10r row counts only when its stretch trough is below 50 by more than the median absolute ws10r seam step on that table (6.93 1min / 7.15 3min, measured over every ws10r seam in the window), peaks mirror it. Steering read before the yes_if: the one idea-89 fail left (3min 09-30 17:33) is a ws10r trough of 48',
     'lines': ['ws3r', 'ws10r', 'ws15r', 'ws30r'],
     'extremum_rule': 'stretch on ws3r, ws10r and ws15r (trough = min of its below-50 stretch, known at the cross back over 50; peak mirrors it); ws30r start extremum = min / max over the 2h lookback at its 50 cross, known at the cross. ws30r / ws10r seam step = x[r1] - x[r1 - 1] at each own-TF seam, known at r1.',
     'condition': 'idea 89 AND a ws10r row needs its trough < 50 - M10 / peak > 50 + M10, M10 = median |ws10r seam step| (6.93 1min, 7.15 3min). The ws10r helper for ws3r rows is unchanged. Base: every ws3r and ws10r stretch trough / peak.',
     'yes_if': C.YES_STD + '; AND precision >= 0.98 on both tables AND events_predicted >= 16 (1min) and >= 15 (3min) AND median lead >= 260 min on both tables', 'script': 'agent09/idea91.py'}
def mk(base_f):
    def f(d):
        M = idea87.med_step(d, 'ws10r')
        Z = {(z['k'], z['kind']): z['v'] for z in h9.both(h9.ext_stretch, d['ws10r'])}
        def ok(k, kd):
            if (k, kd) not in Z:
                return True
            v = Z[(k, kd)]
            return v < 50 - M if kd == 'over77' else v > 50 + M
        return s4.filt(base_f(d), ok)
    return f
f = mk(idea89.f)
b = idea68.b
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.98 and o[k][0]['median_lead_min'] >= 260 for k in ('1min', '3min')) and o['1min'][0]['events_predicted'] >= 16 and o['3min'][0]['events_predicted'] >= 15)
    s3.show_ev('i91', f)

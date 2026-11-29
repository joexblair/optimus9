import common as C, h9, s3, s4, idea87, numpy as np, data as D
E = {'n': 93, 'idea': 'the seam jump as the moment the ws30r extremum is known, before the 50 cross: inside each ws30r below-50 stretch, the first ws30r 30-min seam whose step is UP by more than the median |ws30r seam step| (6.25 1min / 6.32 3min) marks the trough as known; with the 2h-lookback ws30r min <= 35 it predicts over77 at that seam row. Peaks mirror it (above-50 stretch, step down, 2h max >= 65). One row per stretch. Idea 87 found the step against the kind right after an event',
     'lines': ['ws30r'],
     'extremum_rule': 'ws30r: inside each below-50 stretch (entered by a cross under 50), the trough = min of ws30r over the 2h lookback up to the first 30-min seam row r1 whose step x[r1] - x[r1 - 1] > M (M = median |ws30r seam step| over the window); KNOWN at r1. Peaks mirror it (step < -M). One per stretch.',
     'condition': 'trough <= 35 -> over77; peak >= 65 -> under23. Base: the same seam row of every ws30r stretch, any depth.',
     'yes_if': C.YES_STD + '; AND precision >= 0.85 on both tables AND events_predicted >= 10 of 17 on both tables AND median lead > 275 min (1min) / 270 min (3min)', 'script': 'agent09/idea93.py'}
def rows(d, deep=35, line='ws30r'):
    x = d[line]; runs, s = h9.side_runs(x); L = d['L2h']; M = idea87.med_step(d, line)
    sr = np.flatnonzero(D.seam_in_row(d, s4.TF[line])); out = []
    for j, (a, b, sd) in enumerate(runs):
        if j == 0:
            continue
        for r in sr[(sr > a) & (sr < b)]:
            st = x[r] - x[r - 1]
            if (sd == -1 and st > M) or (sd == 1 and st < -M):
                seg = x[max(0, r - L):r + 1]
                if sd == -1 and (deep is None or seg.min() <= deep):
                    out.append((int(r), 'over77'))
                elif sd == 1 and (deep is None or seg.max() >= 100 - deep):
                    out.append((int(r), 'under23'))
                break
    return out
f = lambda d: rows(d)
b = lambda d: rows(d, None)
if __name__ == '__main__':
    C.go(E, f, b, lambda o: C.yes_std(o) and all(o[k][0]['precision'] >= 0.85 and o[k][0]['events_predicted'] >= 10 for k in ('1min', '3min')) and o['1min'][0]['median_lead_min'] > 275 and o['3min'][0]['median_lead_min'] > 270)
    s3.show_ev('i93', f)

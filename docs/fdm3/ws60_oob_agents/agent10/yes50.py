"""The yes_if of every idea for the CURRENT ws60r-to-oob events (data.py, HIS 1129: a cross counts only when ws60r has
crossed 50 since the last cross of the same kind; 17 events on each table; the base rate is taken at the same ws60r
level). WRITTEN BEFORE ANY IDEA WAS SCORED ON THESE EVENTS (2026-11-29, sitting 1).

The ideas were first run on the every-cross events (72 / 56). data.py changed during the sitting. Each idea keeps its
rule and condition; its yes_if below keeps the form of its first yes_if, with event-count thresholds restated for 17
events and references to other ideas read from those ideas' re-scored numbers. The first yes_if and its result stay in
the entry as `first_run`.

base_precision below = the base at the same ws60r level (above 50 / not above 50), taken per cell (extremum kind, level)
(the brief's 'the same kind of extremum'), weighted by the idea's predictions in each cell.
"""
LV = 'base precision at the same ws60r level'


def std(L=0.10, ev=8, days=5):
    txt = ('on BOTH tables: precision >= %s + %.2f, events_predicted >= %d of 17, held on >= %d of 7 days'
           % (LV, L, ev, days))

    def f(R, E):
        for k in ('1min', '3min'):
            r, b = R[k], R['base'][k]
            if r['precision'] is None or b['precision_at_level'] is None:
                return False
            if not (r['precision'] >= b['precision_at_level'] + L and r['events_predicted'] >= ev
                    and r['days_held'] >= days):
                return False
        return True
    return txt, f


def _all(cond):
    return lambda R, E: all(cond(R[k], R['base'][k], k, E) for k in ('1min', '3min'))


def _lead(r):
    return r['median_lead_min'] if r['median_lead_min'] is not None else -1


YES = {n: std() for n in range(1, 26)}
YES[14] = std(L=0.08)
YES[18] = std(L=0.10, ev=5, days=4)
YES[12] = ('on BOTH tables: precision >= idea 11 precision - 0.03 AND events_predicted >= idea 11 events_predicted + 1',
           _all(lambda r, b, k, E: r['precision'] >= E[11][k]['precision'] - 0.03
                and r['events_predicted'] >= E[11][k]['events_predicted'] + 1))
YES[17] = ('on BOTH tables: median lead >= idea 12 median lead + 15 min AND precision >= 0.85 AND '
           'events_predicted >= 12 of 17',
           _all(lambda r, b, k, E: _lead(r) >= _lead(E[12][k]) + 15 and r['precision'] >= 0.85
                and r['events_predicted'] >= 12))
YES[19] = ('on BOTH tables: precision >= base precision + 0.04 AND events_predicted >= base events_predicted - 1',
           _all(lambda r, b, k, E: r['precision'] >= b['precision'] + 0.04
                and r['events_predicted'] >= b['events_predicted'] - 1))
YES[20] = ('on BOTH tables: precision >= base precision + 0.03 AND events_predicted >= base events_predicted - 1 AND '
           'median lead >= base median lead - 15 min',
           _all(lambda r, b, k, E: r['precision'] >= b['precision'] + 0.03
                and r['events_predicted'] >= b['events_predicted'] - 1 and _lead(r) >= _lead(b) - 15))
YES[21] = ('on BOTH tables: precision >= 0.95 AND episode precision >= 0.90 AND events_predicted >= 14 of 17',
           _all(lambda r, b, k, E: r['precision'] >= 0.95 and r['episodes'][0] / r['episodes'][1] >= 0.90
                and r['events_predicted'] >= 14))
YES[22] = ('on BOTH tables: precision >= 0.95 AND median lead >= idea 21 median lead + 10 min AND '
           'events_predicted >= 14 of 17',
           _all(lambda r, b, k, E: r['precision'] >= 0.95 and _lead(r) >= _lead(E[21][k]) + 10
                and r['events_predicted'] >= 14))
YES[23] = ('on BOTH tables: precision >= 0.95 AND median lead >= idea 22 median lead - 10 min AND '
           'events_predicted >= 14 of 17',
           _all(lambda r, b, k, E: r['precision'] >= 0.95 and _lead(r) >= _lead(E[22][k]) - 10
                and r['events_predicted'] >= 14))
YES[24] = ('on BOTH tables: precision >= 0.97 AND median lead >= idea 21 median lead + 5 min AND '
           'events_predicted >= idea 21 events_predicted - 1',
           _all(lambda r, b, k, E: r['precision'] >= 0.97 and _lead(r) >= _lead(E[21][k]) + 5
                and r['events_predicted'] >= E[21][k]['events_predicted'] - 1))
YES[25] = ('on BOTH tables: precision >= 0.90 AND median lead >= idea 22 median lead + 10 min AND '
           'events_predicted >= 14 of 17',
           _all(lambda r, b, k, E: r['precision'] >= 0.90 and _lead(r) >= _lead(E[22][k]) + 10
                and r['events_predicted'] >= 14))

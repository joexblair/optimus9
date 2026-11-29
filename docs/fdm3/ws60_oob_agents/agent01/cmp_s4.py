"""sitting 4 comparison: per-event earliest-correct lead of the top candidates, and the median over the events all of
them reach (a like-for-like lead)."""
import numpy as np
import h, h2, h3, h5
def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)
C = {
 '95': lambda d: h5.arm_filter(d, h5.fence(d) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj)),
 '99': lambda d: h5.arm_filter(d, h5.fence(d) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'])),
 '85': lambda d: h5.arm_filter(d, h5.fence(d) + h5.p60(d, filt=fj)),
 '54': lambda d: h5.fence(d) + h3.opp_last(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'])),
 '39': lambda d: h5.fence(d),
 '96': lambda d: h5.arm_filter(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj)),
}
for k in ('1min', '3min'):
    L = {n: {r[0]: r[4] for r in h3.gap_table(k, f)} for n, f in C.items()}
    evs = [e for e in L['95']]
    common = [e for e in evs if all(L[n][e] is not None for n in C)]
    print(k, 'events all reach:', len(common))
    for n in C:
        s = h2.evaluate(h2.load(k), C[n](h2.load(k)))
        v = [L[n][e] for e in common]
        print('  %-3s %d/%d ev %d/17 median-all %s | median over the %d common %s' % (n, s['correct'], s['predictions'], s['events_predicted'], s['median_lead_min'], len(common), np.median(v)))
    print('  per event (95 / 99 / 85 / 54 / 39 / 96):')
    for e in evs:
        print('   ', e, ' '.join('%6s' % (L[n][e] if L[n][e] is not None else '-') for n in C))

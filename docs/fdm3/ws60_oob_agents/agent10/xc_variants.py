"""round 1: variants of C1 (agent01 idea 95) on more trigger lines, built from agent01's own helpers (read only), plus
the event-order control on every row. Dumps to agent10/xc/<id>.json; score with  python3 -B xc_score.py <ids>.

BAR, written before the run: a variant improves C1 only if, on BOTH tables, it keeps 0 wrong predictions and 17 of 17
events AND its stable lead over the 17 events (mean, missed = 0) is longer than C1's (490.8 / 478.8 min).

  V1  C1 with the trigger on ws3r OR ws5r. For a ws5r trigger the agreeing lines are ws10r, ws15r, ws30r, as for ws3r.
  V2  C1 with the trigger on ws3r, ws5r OR ws10r. For a ws10r trigger the agreeing lines are ws15r and ws30r.
  V3  C1 with the fence part (a trigger extremum known while ws60r < 23 / > 77) taken from ws3r, ws5r, ws10r, ws15r
      and ws30r, and the in-fence part on ws3r only, as in C1.
  V4  as V3 with the fence part on ws3r, ws10r, ws15r and ws30r (no ws5r): C1's own line set. Added after reading
      agent01's round-1 message (its NEW2), to reproduce it; V3 is the same rule as agent01's NEW1.
  V5  as V3 without the seam-jump read in the in-fence part (agent01's check of its in-sample seam-jump choice).
  ALT the event-order control: at EVERY row in the window after the first ws60r-to-oob, the kind opposite to the last
      ws60r-to-oob at or before that row. No line is read.
All of them keep C1's arming filter (the called kind armed at T) and C1's seam-jump read (ws60r's last 60-min seam jump
> 0 for a trough, < 0 for a peak).
"""
import io
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
MY = ROOT + '/agent10'
sys.path.insert(0, ROOT + '/agent01')
sys.path.insert(1, ROOT)
so = sys.stdout; sys.stdout = io.StringIO()
import h  # noqa: E402
import h2  # noqa: E402
import h5  # noqa: E402
sys.stdout = so


def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)


AGREE = {'ws3r': ['ws30r', 'ws15r', 'ws10r'], 'ws5r': ['ws30r', 'ws15r', 'ws10r'], 'ws10r': ['ws30r', 'ws15r']}


def c1(d, trig=('ws3r',), fence_lines=None, jump=True):
    P = []
    for L in (fence_lines or trig):
        P += h5.fence(d, L)
    for L in trig:
        P += h2.conf(d, L, AGREE[L], filt=fj if jump else None)
    return h5.arm_filter(d, sorted(set(P)))


def alt(d):
    out = []
    for t in range(len(d['ws60r'])):
        q = d['lst'][t]
        if d['in_window'][t] and q >= 0 and d['in_window'][d['ev_all'][q][0]]:
            out.append((t, 'over77' if d['ev_all'][q][1] == 'under23' else 'under23'))
    return out


V = {'V0': lambda d: c1(d),
     'V1': lambda d: c1(d, ('ws3r', 'ws5r')),
     'V2': lambda d: c1(d, ('ws3r', 'ws5r', 'ws10r')),
     'V3': lambda d: c1(d, ('ws3r',), ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')),
     'V4': lambda d: c1(d, ('ws3r',), ('ws3r', 'ws10r', 'ws15r', 'ws30r')),
     'V5': lambda d: c1(d, ('ws3r',), ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'), jump=False),
     'ALT': alt}

if __name__ == '__main__':
    for vid in (sys.argv[1:] or list(V)):
        out = {}
        for k in ('1min', '3min'):
            so = sys.stdout; sys.stdout = io.StringIO()
            d = h2.load(k)
            P = V[vid](d)
            sys.stdout = so
            out[k] = {'rows': [int(t) for t, _ in P], 'kinds': [kk for _, kk in P], 'ends': None,
                      'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms']))}
        with open(MY + '/xc/%s.json' % vid, 'w') as f:
            json.dump(out, f)
        print(vid, {k: len(out[k]['rows']) for k in out})

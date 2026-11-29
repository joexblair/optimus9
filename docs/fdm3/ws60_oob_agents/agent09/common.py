"""agent09 shared yes_if templates and small builders, reused by every idea script."""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09')
import h9
import numpy as np


def yes_std(out, lift=0.10, held=5, minp=10):
    """yes when, on BOTH tables: precision >= base precision + lift, days_held >= held, predictions >= minp."""
    for k in ('1min', '3min'):
        r, b = out[k]
        bp = b.get('precision_at_level')
        if r['predictions'] < minp or r['precision'] is None or bp is None:
            return False
        if r['precision'] < bp + lift or r['days_held'] < held:
            return False
    return True


YES_STD = ('on BOTH tables: precision >= base precision at ws60r level + 0.10, days_held >= 5 of 7 (day precision > '
           'day base precision at level), and >= 10 predictions')


def preds(exts, keep=lambda z, d: True, d=None):
    return [(z['k'], z['kind']) for z in exts if keep(z, d)]


def go(entry, fn_preds, fn_base, yes_fn=yes_std):
    out = h9.run('n%02d' % entry['n'], fn_preds, fn_base)
    h9.pending(entry, out, yes_fn)
    return out


# ---- sitting 2 builders -------------------------------------------------------------------------------------------
def gate30(d, minage=120, maxage=None, deep=25, gate_line='ws30r', ext_fn=None):
    """keep(z, d) for the ws30r side gate of ideas 22 / 25: a trough known at k needs gate_line[k] > 50 and (side age >
    minage min OR the last gate_line stretch extremum is a trough <= deep); age <= maxage min when maxage is given.
    Peaks mirror it (side below 50, last extremum a peak >= 100 - deep). deep=None drops the deep-start branch."""
    age, s = h9.side_age(d[gate_line]); m = h9.STEP_MIN[d['k']]
    X = h9.both(ext_fn or h9.ext_stretch, d[gate_line])
    def keep(z, dd=None):
        k = z['k']; up = z['ext'] == 'trough'
        if s[k] != (1 if up else -1):
            return False
        if maxage is not None and age[k] * m > maxage:
            return False
        if age[k] * m > minage:
            return True
        if deep is None:
            return False
        q = h9.last_ext_before(X, k)
        return q is not None and ((up and q['ext'] == 'trough' and q['v'] <= deep) or
                                  (not up and q['ext'] == 'peak' and q['v'] >= 100 - deep))
    return keep


def ext2(d, fn=None, lines=('ws10r', 'ws15r'), *args):
    fn = fn or h9.ext_stretch
    out = []
    for ln in lines:
        out += [dict(z, line=ln) for z in h9.both(fn, d[ln], *args)]
    return sorted(out, key=lambda z: z['k'])


def both_and(keep1, keep2):
    return lambda z, d=None: keep1(z, d) and keep2(z, d)


def first_per_side(d, exts, keep, gate_line='ws30r'):
    """keep only the FIRST kept extremum of each kind on each gate_line side of 50 (the side the row k sits on)."""
    age, s = h9.side_age(d[gate_line])
    seen, out = set(), []
    for z in exts:
        if not keep(z):
            continue
        side_start = z['k'] - age[z['k']]
        key = (side_start, z['ext'])
        if key in seen:
            continue
        seen.add(key)
        out.append((z['k'], z['kind']))
    return out


def rebound_open(d, D=10, deep=35, line='ws30r'):
    """per row: +1 when line is below 50, its current below-50 stretch has risen >= D above its running min at some row
    <= k (the trough is known by the rebound), and the min of line over the 2h lookback up to k <= deep; -1 mirrors it
    above 50 (fallen >= D below the running max, 2h max >= 100 - deep); 0 otherwise. Causal: uses rows <= k only."""
    x = d[line]; n = len(x); L = d['L2h']; out = np.zeros(n, int)
    runs, _ = h9.side_runs(x)
    for a, b, sd in runs:
        seg = x[a:b]
        if sd == -1:
            m = np.minimum.accumulate(seg); hit = seg >= m + D
        else:
            m = np.maximum.accumulate(seg); hit = seg <= m - D
        known = np.maximum.accumulate(hit)
        for i in range(a, b):
            if not known[i - a]:
                continue
            lo = max(0, i - L)
            if sd == -1 and x[lo:i + 1].min() <= deep:
                out[i] = 1
            elif sd == 1 and x[lo:i + 1].max() >= 100 - deep:
                out[i] = -1
    return out

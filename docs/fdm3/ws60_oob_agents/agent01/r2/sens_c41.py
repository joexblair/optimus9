"""round 2, test N (neighbours) part 3: C41c (agent09 entry 100, thresholds read causally by agent04) with ONE knob moved
one step at a time. Built from agent09's own functions (s3.g47, idea62.gmin, s4.mk_agree, h9, idea89.mk) and
agent04's run_med; only the knob values change. Writes agent01/r2/preds/sens/C41c_<tag>.json (get2.py format).

Knobs (C41c value -> neighbours):
  dtr  2h-lookback ws30r start trough depth (<=)        35  -> 30, 40
  dpk  start peak depth (>= 100 - dpk)                  35  -> 30, 40
  amax ws30r side age max (min)                         240 -> 180, 300
  amin ws30r side age min (min, '>')                    30  -> 15, 45
  maxa ws10r side age for an under23 ws3r row (min)     120 -> 90, 150
  f30  factor on the causal ws30r median |seam step|    1   -> 0.75, 1.25
  f15  factor on the causal ws15r median |seam step|    1   -> 0.75, 1.25
python3 -B sens_c41.py
"""
import contextlib
import io
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
A9 = ROOT + '/agent09'
sys.path.insert(0, ROOT + '/agent04/chat1')
sys.path.insert(0, A9)
sys.path.insert(2, ROOT)
OUT = ROOT + '/agent01/r2/preds/sens'
with contextlib.redirect_stdout(io.StringIO()):
    import common as C
    import h9
    import s3
    import s4
    import idea62
    import idea89
    import c41_causal as CC


def f80(dtr=35, dpk=35, amax=240, amin=30):
    """idea80.mk with its hard-coded 35 / 240 exposed (agent09 idea80.py body, unchanged otherwise)."""
    def f(d):
        g = C.both_and(s3.g47(d, dtr, amax, dpk), idea62.gmin(d, amin))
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


def mk_c(base_f, line, fac):
    def f(d):
        J = s4.jump_at(d, line)
        M = CC.run_med(d, line) * fac
        return s4.filt(base_f(d), lambda k, kd: J[k] * s4.kind_sign(kd) >= -M[k])
    return f


def c41c(dtr=35, dpk=35, amax=240, amin=30, maxa=120, f30=1.0, f15=1.0):
    return mk_c(mk_c(idea89.mk(f80(dtr, dpk, amax, amin), maxa), 'ws30r', f30), 'ws15r', f15)


BASE = dict(dtr=35, dpk=35, amax=240, amin=30, maxa=120, f30=1.0, f15=1.0)
STEPS = {'dtr': (30, 40), 'dpk': (30, 40), 'amax': (180, 300), 'amin': (15, 45), 'maxa': (90, 150),
         'f30': (0.75, 1.25), 'f15': (0.75, 1.25)}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    os.chdir(ROOT + '/agent01/r2')
    V = {'base': dict(BASE)}
    for kn, vals in STEPS.items():
        for v in vals:
            V['%s=%s' % (kn, v)] = dict(BASE, **{kn: v})
    D_ = {k: h9.load(k) for k in ('1min', '3min')}
    for tag, kw in V.items():
        out = {}
        with contextlib.redirect_stdout(io.StringIO()):
            for k in ('1min', '3min'):
                d = D_[k]
                P = c41c(**kw)(d)
                out[k] = sorted({(str(d['ts_utc'][int(t)]), kd) for t, kd in P})
        json.dump(out, open(os.path.join(OUT, 'C41c_%s.json' % tag), 'w'))
        print(tag, {k: len(v) for k, v in out.items()})
    # the base variant must equal agent04's own C41c (get2.py C41c)
    ref = json.load(open(ROOT + '/agent01/r2/preds/C41c.json'))
    got = json.load(open(os.path.join(OUT, 'C41c_base.json')))
    print('base == agent04 C41c:', all(sorted(map(tuple, ref[k])) == sorted(map(tuple, got[k])) for k in ('1min', '3min')))

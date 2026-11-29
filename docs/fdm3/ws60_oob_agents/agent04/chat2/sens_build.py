"""Chat round 2 (agent04), test R2-K: the knob neighbourhood of the one read that gives each 0-wrong contender its
0 wrong. ONE knob is moved at a time, every other part at its author's value. The bar is in sens_score.py (set before
the run). Builders (one process per author, the helper module names collide):
  a01  C1 / C51 / C52 with the ws60r 60-min seam-jump read moved: a trough needs jump > x, a peak needs jump < -x
       (author: x = 0), x in X01. Built with agent10's xc_variants.c1 on agent01's own helpers (V0 = C1, V3 = C51,
       V4 = C52), with its fj replaced.
  a09  C41c with both seam-step blocks moved: J * sign >= -f * M (author: f = 1; M = the causal running median), f in F09.
  a03  C53 = C11 with agent03's post-seam read moved: ws60r at the last row read <= b min after the hh:00 seam minus
       ws60r at the last row read <= a min after it (author, his words: a = 5, b = 10), (a, b) in AB03.
Writes chat2/sens/<id>.json in capture.py's format. Run: python3 -B sens_build.py a01|a09|a03"""
import io, json, os, sys
sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'sens')
sys.path.insert(0, os.path.join(ROOT, 'agent04', 'chat1'))
from capture import norm  # noqa: E402
X01 = (-2.0, -1.0, 0.0, 1.0, 2.0)
F09 = (0.5, 0.75, 1.0, 1.25, 1.5)
AB03 = [(a, b) for a in (4, 5, 6) for b in (9, 10, 11)]
L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')


def dump(name, got):
    json.dump(got, open(os.path.join(OUT, name + '.json'), 'w'))
    print(name, {k: len(v) for k, v in got.items() if not k.startswith('b')}, file=sys.__stdout__)


def a01():
    os.chdir(HERE)
    sys.path.insert(0, os.path.join(ROOT, 'agent10'))
    _o = sys.stdout; sys.stdout = io.StringIO()
    import xc_variants as XV, h2, h5
    sys.stdout = _o
    for x in X01:
        def fj(d, e, T, x=x):
            s = h5.last_step(d, 'ws60r', 60)[T]
            return (e['kind'] == 'trough' and s > x) or (e['kind'] == 'peak' and s < -x)
        XV.fj = fj
        for nm, f in (('C1', lambda d: XV.c1(d)), ('C51', lambda d: XV.c1(d, ('ws3r',), L5)),
                      ('C52', lambda d: XV.c1(d, ('ws3r',), ('ws3r', 'ws10r', 'ws15r', 'ws30r')))):
            got = {}
            for k in ('1min', '3min'):
                _o = sys.stdout; sys.stdout = io.StringIO()
                d = h2.load(k); P = f(d)
                sys.stdout = _o
                got[k] = norm(d, P); got['b' + k] = []
            dump('%s_x%+g' % (nm, x), got)


def a09():
    os.chdir(HERE)
    import c41_causal as Q
    import numpy as np
    s4, idea89, idea80, h9 = Q.s4, Q.idea89, Q.idea80, Q.h9
    for fk in F09:
        def mk(base_f, line, fk=fk):
            def f(d):
                J = s4.jump_at(d, line); M = Q.run_med(d, line)
                return s4.filt(base_f(d), lambda k, kd: J[k] * s4.kind_sign(kd) >= -fk * M[k])
            return f
        F = mk(mk(idea89.mk(idea80.mk(35)), 'ws30r'), 'ws15r')
        got = {}
        for k in ('1min', '3min'):
            d = h9.load(k); got[k] = norm(d, F(d)); got['b' + k] = []
        dump('C41c_f%g' % fk, got)


def a03():
    os.chdir(HERE)
    sys.path.insert(0, os.path.join(ROOT, 'agent03')); sys.path.insert(1, ROOT)
    import numpy as np
    _o = sys.stdout; sys.stdout = io.StringIO()
    import data as D
    import h3 as H
    import chat1_seam as Q
    sys.stdout = _o
    g11 = json.load(open(os.path.join(ROOT, 'agent04', 'chat1', 'preds', 'C11.json')))

    def intent(d, A, B):            # agent03 chat1_seam.intent with 5.0 / 10.0 replaced by A / B (same row search)
        s = np.flatnonzero(D.seam_in_row(d, 60)); w = d['ws60r']; ms = D.minutes_since_seam(d, 60)
        sr = D.seam_in_row(d, 60)
        out = np.full(d['n'], np.nan); cur = np.nan; nxt = {}
        for a in s:
            r5 = [i for i in range(a, min(a + 12, d['n'])) if ms[i] <= A and (i == a or not sr[i])]
            r10 = [i for i in range(a, min(a + 12, d['n'])) if ms[i] <= B and (i == a or not sr[i])]
            if r5 and r10 and r10[-1] > r5[-1]:
                nxt[r10[-1]] = w[r10[-1]] - w[r5[-1]]
        for t in range(d['n']):
            if t in nxt:
                cur = nxt[t]
            out[t] = cur
        return out
    for A, B in AB03:
        got = {}
        for k in ('1min', '3min'):
            d = H.get(k)
            idx = {t: i for i, t in enumerate(d['ts_utc'])}
            rows = sorted(set((idx[t], kd) for t, kd, h_ in g11[k]))
            if (A, B) == (5, 10):
                assert np.array_equal(np.nan_to_num(intent(d, 5.0, 10.0), nan=-999), np.nan_to_num(Q.intent(d), nan=-999))
            got[k] = norm(d, Q.filt(d, rows, intent(d, float(A), float(B)))); got['b' + k] = []
        dump('C53_a%d_b%d' % (A, B), got)


if __name__ == '__main__':
    {'a01': a01, 'a09': a09, 'a03': a03}[sys.argv[1]]()

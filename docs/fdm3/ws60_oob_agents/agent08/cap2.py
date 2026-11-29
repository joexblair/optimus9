"""agent08 chat round 2: capture the round-1 new candidates (C51-C64) and their causal parts from their AUTHORS' OWN
code, with the same write guard as cap.py (nothing is written outside agent08/ or the scratch dir).
python3 -B cap2.py ID  ->  agent08/capt/ID.json   (same format as cap.py; 'author' holds the author's scorer numbers
where the author has one, else None)
Parts captured here:
  C41c   agent04/chat1/c41_causal.py f_c (C41 with both seam-step medians read over seam rows <= k)
  C48c4  agent04/chat1/c48_causal.py gen_c (C48 with the causal running median; agent04's build)
  V3 V4  agent10/xc_variants.py (= agent01 NEW1 / NEW2, agent10's build)
  A03NEW1x agent03 chat1_seam.filt(intent) on agent03's own C11 builder (agent03's NEW1, built in agent03's code)
Unions (C54 C55 C57 C58 C60 C61 C62) are made in xs2.py from the captured parts.
"""
import contextlib
import io
import json
import os
import sys

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import cap  # noqa: E402  (installs the open() guard)
from cap import A, ME, T, _open, into, pack  # noqa: E402


def c41c():
    into('agent09')
    sys.path.insert(0, A + 'agent04/chat1')
    import h9
    import c41_causal as Q
    out = {}
    for k in T:
        d = h9.load(k)
        P = Q.f_c(d)
        W = Q.f_w(d)
        out[k] = {'preds': pack(P), 'author': None, 'whole_window_preds': pack(W)}
    return out


def c48c4():
    into('agent10')
    sys.path.insert(0, A + 'agent04/chat1')
    import h10 as H
    import c48_causal as Q
    out = {}
    for k in T:
        d = H.load(k)
        i, kk = Q.gen_c(d)
        out[k] = {'preds': pack(zip(list(i), list(kk))), 'author': None}
    return out


def a10v(vid):
    into('agent10')
    import xc_variants as XV
    import h2
    out = {}
    for k in T:
        d = h2.load(k)
        P = XV.V[vid](d)
        out[k] = {'preds': pack(P), 'author': None}
    return out


def a03new1():
    into('agent03')
    import h3 as H
    import ideas2
    import chat1_seam as Q
    meta, build = ideas2.IDEAS[48]
    out = {}
    for k in T:
        d = H.get(k)
        p, bp = build(d)
        rows = pack(p)
        f = Q.filt(d, rows, Q.intent(d))
        r = H.score(d, f)
        out[k] = {'preds': pack(f), 'author': {'correct': int(r['correct']), 'predictions': int(r['predictions']),
                                               'events_predicted': int(r['events_predicted']),
                                               'median_lead_min': r['median_lead_min']}}
    return out


def c41core():
    into('agent09')
    import h9
    import common
    common.go = lambda *a, **kw: None
    import idea80
    import idea89
    f = idea89.mk(idea80.mk(35))
    return {k: {'preds': pack(f(h9.load(k))), 'author': None} for k in T}


def b_a09():
    into('agent09')
    import h9
    import common
    common.go = lambda *a, **kw: None
    import idea68
    return {k: {'preds': pack(idea68.b(h9.load(k))), 'author': None} for k in T}


def b_a01x4():
    into('agent01')
    import h
    import h2
    out = {}
    for k in T:
        d = h2.load(k)
        P = [p for L in ('ws3r', 'ws10r', 'ws15r', 'ws30r') for p in h.allext(d, L, 'xback')]
        out[k] = {'preds': pack(P), 'author': None}
    return out


def a01new2b():
    into('agent01')
    sys.path.insert(0, A + 'agent01/r1')
    import h2
    import h5
    import new as NW
    out = {}
    for k in T:
        d = h2.load(k)
        P = h5.arm_filter(d, NW.fence_on(d, ('ws3r', 'ws10r', 'ws15r', 'ws30r')) + NW.band99(d))
        out[k] = {'preds': pack(P), 'author': None}
    return out


def b_c11():
    into('agent03')
    import h3 as H
    import ideas2
    meta, build = ideas2.IDEAS[48]
    out = {}
    for k in T:
        p, bp = build(H.get(k))
        out[k] = {'preds': pack(bp), 'author': None}
    return out


def b_i95():
    into('agent10')
    import h10 as H
    import i95
    out = {}
    for k in T:
        i, kk = i95.trig(H.load(k))
        out[k] = {'preds': pack(zip(list(i), list(kk))), 'author': None}
    return out


C = {'B_C11': (b_c11,), 'B_i95': (b_i95,), 'C41core': (c41core,), 'B_A09': (b_a09,), 'B_A01x4': (b_a01x4,), 'A01NEW2B': (a01new2b,), 'C41c': (c41c,), 'C48c4': (c48c4,), 'V3': (a10v, 'V3'), 'V4': (a10v, 'V4'), 'A03NEW1x': (a03new1,)}

if __name__ == '__main__':
    cid = sys.argv[1]
    f, *args = C[cid]
    with contextlib.redirect_stdout(io.StringIO()):
        out = f(*args)
    with _open(ME + 'capt/%s.json' % cid, 'w') as fh:
        json.dump(out, fh, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    print(cid, ' | '.join('%s n preds %d' % (k, len(out[k]['preds'])) for k in T))

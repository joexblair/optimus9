"""Chat round 2: capture the round-1 candidates (C51-C64) from their AUTHORS' OWN code, without running any author main.

One group per process (the agents' helper module names collide). Nothing is written outside agent06/ (bytecode off;
only author functions are called, never a main or a runner).
  a01   C51 = agent01 r1/new.py NEW['NEW1'], C52 = NEW['NEW2'];  C63 = agent10 xc_variants V['V3'], C64 = V['V4']
        (xc_variants builds on agent01's h / h2 / h5, so it shares this process)
  a04   C41c = agent04 chat1/c41_causal.f_c (C41 with the running-median thresholds), C41w = its f_w (agent09's own
        whole-window C41, for the check), C56 = agent04 chat1/c48_causal.gen_c
  a08   C59 = agent08 c48_causal.py gen_c (its function source only: the file's top level writes to capt/, so it is
        not run), executed on agent10's modules as the file does
  a03   C53 = agent03 chat1_seam.filt(C11 calls, chat1_seam.intent) - the C11 calls are agent03's own (r1 capture)
Unions (C54, C55, C57, C58, C60, C61, C62) are built in r2_score.py from these lists and the round-1 captures.
Output: agent06/r2/preds_<group>.json = {cid: {'1min': [[ts_utc, kind], ...], '3min': [...]}}
Run: python3 -B r2_capture.py a01 | a04 | a08 | a03
"""
import ast
import io
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
ME = ROOT + '/agent06'
OUT = ME + '/r2'
T = ('1min', '3min')


def kind_of(k):
    if k in ('over77', 'under23'):
        return k
    if k in ('trough', 'peak'):
        return 'over77' if k == 'trough' else 'under23'
    return {1: 'over77', -1: 'under23'}[int(k)]


def to_ts(d, P):
    if isinstance(P, tuple) and len(P) == 2 and hasattr(P[0], 'dtype'):
        P = list(zip(P[0].tolist(), P[1].tolist()))
    return sorted({(str(d['ts_utc'][int(p[0])]), kind_of(p[1])) for p in P})


def quiet(f, *a):
    o = sys.stdout; sys.stdout = io.StringIO()
    try:
        return f(*a)
    finally:
        sys.stdout = o


def g_a01():
    sys.path.insert(0, ROOT + '/agent01/r1'); sys.path.insert(1, ROOT + '/agent01'); sys.path.insert(2, ROOT)
    os.chdir(ME)
    import new  # agent01 r1/new.py (main guarded)
    import h2
    sys.path.insert(0, ROOT + '/agent10')
    import xc_variants as XV  # agent10 (main guarded)
    res = {}
    for cid, f in (('C51', new.NEW['NEW1']), ('C52', new.NEW['NEW2']), ('C63', XV.V['V3']), ('C64', XV.V['V4'])):
        res[cid] = {k: to_ts(quiet(h2.load, k), quiet(f, quiet(h2.load, k))) for k in T}
    return res


def g_a04():
    sys.path.insert(0, ROOT + '/agent04/chat1')
    os.chdir(ME)
    import c41_causal as A  # agent04 (main guarded); imports agent09's h9, s4, idea68/80/87/89
    res = {}
    for k in T:
        d = quiet(A.h9.load, k)
        res.setdefault('C41c', {})[k] = to_ts(d, quiet(A.f_c, d))
        res.setdefault('C41w', {})[k] = to_ts(d, quiet(A.f_w, d))
    import c48_causal as B  # agent04 (main guarded); imports agent10's h10, h10x, h10y, i95
    for k in T:
        d = quiet(B.H.load, k)
        res.setdefault('C56', {})[k] = to_ts(d, quiet(B.gen_c, d))
    return res


def g_a08():
    A10 = ROOT + '/agent10'
    sys.path.insert(0, A10); sys.path.insert(1, ROOT)
    os.chdir(ME)
    import numpy as np
    o = sys.stdout; sys.stdout = io.StringIO()
    import data as D
    import h10 as H, h10x as X, h10y as Y, i95
    sys.stdout = o
    src = open(ROOT + '/agent08/c48_causal.py').read()
    fn = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == 'gen_c'][0]
    g = {'np': np, 'D': D, 'H': H, 'X': X, 'Y': Y, 'i95': i95}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), 'agent08/c48_causal.py', 'exec'), g)
    res = {'C59': {}}
    for k in T:
        d = quiet(H.load, k)
        res['C59'][k] = to_ts(d, quiet(g['gen_c'], d))
    return res


def g_a03():
    sys.path.insert(0, ROOT + '/agent03'); sys.path.insert(1, ROOT)
    os.chdir(ME)
    import h3 as H
    import chat1_seam as Q  # agent03 (main guarded)
    C11 = json.load(open(ME + '/r1/preds_agent03.json'))['C11']
    res = {'C53': {}}
    for k in T:
        d = quiet(H.get, k)
        row = {s: i for i, s in enumerate(d['ts_utc'])}
        pr = sorted({(row[s], kk) for s, kk in C11[k]})
        res['C53'][k] = to_ts(d, Q.filt(d, pr, quiet(Q.intent, d)))
    return res


if __name__ == '__main__':
    grp = sys.argv[1]
    os.makedirs(OUT, exist_ok=True)
    r = {'a01': g_a01, 'a04': g_a04, 'a08': g_a08, 'a03': g_a03}[grp]()
    json.dump(r, open(OUT + '/preds_%s.json' % grp, 'w'))
    print(grp, {c: {k: len(v[k]) for k in T} for c, v in r.items()})

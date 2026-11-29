"""Chat round 2 (agent04): capture the round-1 new candidates C51..C64 from their AUTHORS' OWN builders, both tables,
without running any author __main__ (no author file is written). Unions are built from the captured members.
Output: agent04/chat2/preds/<CID>.json = {'1min': [[ts_utc, kind, None], ...], '3min': [...], 'b1min': [...], 'b3min': [...]}
Run: python3 -B capture2.py C51      (one process per builder: the agents' helper module names collide)
     python3 -B capture2.py unions   (unions of captured members, after the builders)"""
import io
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'preds')
P1 = os.path.join(ROOT, 'agent04', 'chat1', 'preds')
sys.path.insert(0, os.path.join(ROOT, 'agent04', 'chat1'))
from capture import norm  # noqa: E402

L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
L4 = ('ws3r', 'ws10r', 'ws15r', 'ws30r')

# unions: id -> members (files in chat1/preds or chat2/preds). 'c' = with C41c (the causal C41, chat1/c41_causal.py)
UNIONS = {
    'C54': ['C1', 'C16', 'C41c'], 'C55': ['C1', 'C41c'], 'C56': ['C48c'],
    'C57': ['C16', 'C41', 'C1'], 'C58': ['C32', 'C41'], 'C62': ['C41', 'C32'],
    'C60': ['C51', 'C41'], 'C61': ['C52', 'C41'],
    # causal forms of the C41 unions (C41 -> C41c)
    'C57c': ['C16', 'C41c', 'C1'], 'C58c': ['C32', 'C41c'], 'C60c': ['C51', 'C41c'], 'C61c': ['C52', 'C41c'],
}


def dump(cid, got):
    json.dump(got, open(os.path.join(OUT, cid + '.json'), 'w'))
    print(cid, {k: len(v) for k, v in got.items()}, file=sys.__stdout__)


def pfile(c):
    for p in (os.path.join(OUT, c + '.json'), os.path.join(P1, c + '.json')):
        if os.path.exists(p):
            return json.load(open(p))
    raise SystemExit('no preds for ' + c)


def a01(cid):
    here = os.path.join(ROOT, 'agent01')
    sys.path.insert(0, os.path.join(here, 'r1')); sys.path.insert(0, here); sys.path.insert(2, ROOT)
    os.chdir(HERE)          # logs (DB handler writes ./logs) stay in my folder
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h, h2
    import new as N
    sys.stdout = _o
    key, bl = {'C51': ('NEW1', L5), 'C52': ('NEW2', L4)}[cid]
    got = {}
    for k in ('1min', '3min'):
        _o = sys.stdout; sys.stdout = io.StringIO()
        d = h2.load(k)
        P = sorted(set(N.NEW[key](d)))
        B = sum((h.allext(d, L) for L in bl), [])
        sys.stdout = _o
        got[k] = norm(d, P); got['b' + k] = norm(d, B)
    dump(cid, got)


def a10(cid):
    here = os.path.join(ROOT, 'agent10')
    sys.path.insert(0, here)
    os.chdir(HERE)          # logs (DB handler writes ./logs) stay in my folder
    _o = sys.stdout; sys.stdout = io.StringIO()
    import xc_variants as XV
    import h, h2
    sys.stdout = _o
    key = {'C63': 'V3', 'C64': 'V4'}[cid]
    got = {}
    for k in ('1min', '3min'):
        _o = sys.stdout; sys.stdout = io.StringIO()
        d = h2.load(k)
        P = XV.V[key](d)
        B = sum((h.allext(d, L) for L in L5), [])
        sys.stdout = _o
        got[k] = norm(d, P); got['b' + k] = norm(d, B)
    dump(cid, got)


def a03(cid):
    here = os.path.join(ROOT, 'agent03')
    sys.path.insert(0, here); sys.path.insert(1, ROOT)
    os.chdir(HERE)          # logs (DB handler writes ./logs) stay in my folder
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h3 as H
    import chat1_seam as Q
    sys.stdout = _o
    g11 = json.load(open(os.path.join(P1, 'C11.json')))          # C11 from agent03's own ideas2.py 48 (chat1 capture)
    got = {}
    for k in ('1min', '3min'):
        _o = sys.stdout; sys.stdout = io.StringIO()
        d = H.get(k)
        sys.stdout = _o
        idx = {t: i for i, t in enumerate(d['ts_utc'])}
        rows = sorted(set((idx[t], kd) for t, kd, h_ in g11[k]))
        P = Q.filt(d, rows, Q.intent(d))
        got[k] = norm(d, P); got['b' + k] = g11['b' + k]
    dump(cid, got)


def a08():
    here = os.path.join(ROOT, 'agent08')
    sys.path.insert(1, ROOT)
    _o = sys.stdout; sys.stdout = io.StringIO()
    import data as D
    sys.stdout = _o
    g = json.load(open(os.path.join(here, 'capt', 'C48c.json')))   # agent08's own dump of C59 (c48_causal.py)
    b = pfile('C48')
    got = {}
    for k in ('1min', '3min'):
        _o = sys.stdout; sys.stdout = io.StringIO()
        d = D.load(k)
        sys.stdout = _o
        got[k] = norm(d, [tuple(x) for x in g[k]['preds']]); got['b' + k] = b['b' + k]
    dump('C59', got)


def unions():
    for cid, mem in UNIONS.items():
        G = [pfile(c) for c in mem]
        got = {}
        for k in ('1min', '3min'):
            seen, P = set(), []
            for g in G:
                for t, kd, h_ in g[k]:
                    if (t, kd) not in seen:
                        seen.add((t, kd)); P.append([t, kd, None])
            got[k] = sorted(P)
            sb, B = set(), []
            for g in G:
                for t, kd, h_ in g['b' + k]:
                    if (t, kd) not in sb:
                        sb.add((t, kd)); B.append([t, kd, None])
            got['b' + k] = sorted(B)
        dump(cid, got)


if __name__ == '__main__':
    a = sys.argv[1]
    if a in ('C51', 'C52'):
        a01(a)
    elif a in ('C63', 'C64'):
        a10(a)
    elif a == 'C53':
        a03(a)
    elif a == 'C59':
        a08()
    elif a == 'unions':
        unions()

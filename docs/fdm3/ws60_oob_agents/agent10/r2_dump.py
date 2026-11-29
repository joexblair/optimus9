"""round 2 cross-check, step 1: dump the round-1 candidates' parts from their authors' own code to agent10/xc/<ID>.json
(the same format as xc_dump.py), then build every union from those dumps.

python3 -B r2_dump.py PART      one author part per process (the agents' helper module names collide):
  A01NEW1 / A01NEW2  agent01/r1/new.py NEW['NEW1'] / NEW['NEW2']           (C51 / C52)
  C53                agent03 C11 (ideas2.IDEAS[48]) + chat1_seam.filt(intent) (agent03/chat1_new.py NEW1)
  C41c               agent04/chat1/c41_causal.py f_c (C41 with both seam-step medians read causally)
  C48c4              agent04/chat1/c48_causal.py gen_c                       (C56)
  C48c8              agent08/c48_causal.py gen_c, copied verbatim (that script writes at import, so it is not run)  (C59)
python3 -B r2_dump.py UNIONS    builds the unions below from the xc dumps; a (row, kind) pair counts once.

The write guard of xc_dump.py is installed first: every write outside agent10/ and the scratchpad is blocked.
"""
import io
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
MY = ROOT + '/agent10'
sys.path.insert(0, MY)
import xc_dump as XD  # noqa: E402  (installs the write guard)

UNIONS = {
    'C54': ['C1', 'C16', 'C41c'], 'C55': ['C1', 'C41c'], 'C57': ['C16', 'C41', 'C1'], 'C58': ['C32', 'C41'],
    'C60': ['A01NEW1', 'C41'], 'C61': ['A01NEW2', 'C41'], 'C62': ['C41', 'C32'],
    # round 2, mine: the causal forms of C60 / C61 / C62 (C41 -> C41c)
    'U60c': ['A01NEW1', 'C41c'], 'U61c': ['A01NEW2', 'C41c'], 'U62c': ['C41c', 'C32'],
}


def put(name, per_table):
    with open(MY + '/xc/%s.json' % name, 'w') as f:
        json.dump(per_table, f)
    print(name, {k: len(v['rows']) for k, v in per_table.items()})


def pack(d, P):
    rows, kinds = [], []
    for x in P:
        rows.append(int(x[0]))
        k = x[1].item() if hasattr(x[1], 'item') else x[1]
        kinds.append(XD.kind_name(k))
    return {'rows': rows, 'kinds': kinds, 'ends': None, 'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms']))}


def quiet(f, *a):
    so = sys.stdout
    sys.stdout = io.StringIO()
    try:
        return f(*a)
    finally:
        sys.stdout = so


def part(name):
    os.chdir(MY)
    out = {}
    if name in ('A01NEW1', 'A01NEW2'):
        sys.path.insert(0, ROOT + '/agent01/r1'); sys.path.insert(1, ROOT + '/agent01'); sys.path.insert(2, ROOT)
        import h2
        import new as N
        f = N.NEW[name[3:]]
        for k in ('1min', '3min'):
            d = quiet(h2.load, k)
            out[k] = pack(d, sorted(set(quiet(f, d))))
    elif name == 'C53':
        sys.path.insert(0, ROOT + '/agent03'); sys.path.insert(1, ROOT)
        import h3
        import ideas2
        import chat1_seam as Q
        meta, fn = ideas2.IDEAS[48]
        for k in ('1min', '3min'):
            d = quiet(h3.get, k)
            P = [(int(p[0]), XD.kind_name(p[1].item() if hasattr(p[1], 'item') else p[1])) for p in quiet(fn, d)[0]]
            out[k] = pack(d, Q.filt(d, sorted(set(P)), Q.intent(d)))
    elif name == 'C41c':
        sys.path.insert(0, ROOT + '/agent04/chat1'); sys.path.insert(1, ROOT + '/agent09'); sys.path.insert(2, ROOT)
        import common
        common.go = lambda *a, **k: None
        import h9
        c41c = quiet(__import__, 'c41_causal')
        for k in ('1min', '3min'):
            d = quiet(h9.load, k)
            out[k] = pack(d, sorted(set(map(tuple, quiet(c41c.f_c, d)))))
    elif name == 'C48c4':
        sys.path.insert(0, ROOT + '/agent04/chat1'); sys.path.insert(1, MY); sys.path.insert(2, ROOT)
        import h10 as H
        c48c = quiet(__import__, 'c48_causal')
        for k in ('1min', '3min'):
            d = quiet(H.load, k)
            i, kk = quiet(c48c.gen_c, d)
            out[k] = pack(d, list(zip(i.tolist(), kk.tolist())))
    elif name == 'C48c8':
        sys.path.insert(1, ROOT)
        import numpy as np
        import data as D
        import h10 as H, h10x as X, h10y as Y, i95

        def gen_c(d):                      # agent08/c48_causal.py gen_c, verbatim
            s = np.flatnonzero(np.asarray(D.seam_in_row(d, 60), bool)); s = s[s > 0]
            steps = np.abs(d['ws60r'][s] - d['ws60r'][s - 1])
            run = np.full(len(d['ws60r']), np.nan)
            for q, row in enumerate(s):
                run[row:] = np.median(steps[:q + 1])
            i, kk = i95.trig(d)
            st = Y.seam_step(d, 'ws60r', 60)[i]
            a = X.beyond(d, i, kk)
            b = X.infence(d, i) & (X.sg(kk) * st >= run[i])
            b[b] = Y.recross(d, i[b], kk[b])
            m = a | b
            return i[m], kk[m]
        for k in ('1min', '3min'):
            d = quiet(H.load, k)
            i, kk = quiet(gen_c, d)
            out[k] = pack(d, list(zip(i.tolist(), kk.tolist())))
    else:
        raise ValueError(name)
    put(name, out)


def unions():
    for name, mem in UNIONS.items():
        Z = [json.load(open(MY + '/xc/%s.json' % m)) for m in mem]
        out = {}
        for k in ('1min', '3min'):
            assert len({(z[k]['ts0'], z[k]['n']) for z in Z}) == 1, (name, k, 'members do not line up')
            S = sorted({(r, q) for z in Z for r, q in zip(z[k]['rows'], z[k]['kinds'])})
            out[k] = {'rows': [r for r, _ in S], 'kinds': [q for _, q in S], 'ends': None,
                      'ts0': Z[0][k]['ts0'], 'n': Z[0][k]['n']}
        put(name, out)


if __name__ == '__main__':
    if sys.argv[1] == 'UNIONS':
        unions()
    else:
        part(sys.argv[1])

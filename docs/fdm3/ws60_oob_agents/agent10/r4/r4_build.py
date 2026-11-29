"""round 4 (agent10): build the turn-rule fence parts and the unions C78 / C79 asks for, plus the same part added to
the other three voted slots, from the xc dumps (agent10/xc/<ID>.json, same format as xc_dump.py).

python3 -B r4/r4_build.py PARTS     dumps the turn-rule fence parts (my h10y.ex_rows rule='turn', dp 10, filtered by
                                    h10x.beyond = trough known while ws60r < 23 / peak known while ws60r > 77):
    T52      = i52.gen (ws3r ws5r ws10r)                          (C78's added part)
    T4       = ws3r ws10r ws15r ws30r                             (C79's added part)
    T5       = ws3r ws5r ws10r ws15r ws30r                        (agent05's U2 part)
    T3       = ws3r                                               (for the C56 slot: ws3r ws60r)
    T3_15_30 = ws3r ws15r ws30r                                   (for the C12 slot: ws3r ws15r ws30r ws60r)
python3 -B r4/r4_build.py UNIONS    builds every union below; a (row, kind) pair counts once.

The turn rule (h10.extrema rule='turn'): a stretch below 50 (cross under 50 at row a .. next cross over 50 at row b)
finds a trough, KNOWN at the first row t > a where the line is dp = 10 points above its running min since a, or at b
if b comes first; value = min of the 2 h lookback ending at t, rows after the previous extremum. Peaks mirror it.
Every read is at or before t. The write guard of xc_dump.py is installed first.
"""
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
MY = ROOT + '/agent10'
sys.path.insert(0, MY)
os.chdir(MY)
import xc_dump as XD  # noqa: E402  (installs the write guard)
import r2_dump as R2  # noqa: E402

PARTS = {
    'T52': None,
    'T4': ('ws3r', 'ws10r', 'ws15r', 'ws30r'),
    'T5': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'),
    'T3': ('ws3r',),
    'T3_15_30': ('ws3r', 'ws15r', 'ws30r'),
}

UNIONS = {
    'C54': ['C1', 'C16', 'C41c'],
    'U61c': ['A01NEW2', 'C41c'],                 # = C65
    'C78': ['C1', 'C16', 'C41c', 'T52'],
    'C79': ['A01NEW2', 'C41c', 'T4'],
    'U2': ['C1', 'C16', 'C41c', 'T5'],          # agent05's U2 (C54 + turn on all five lines)
    'C56T': ['C48c4', 'T3'],                     # C56 + ws3r turn-rule fence part
    'C12T3': ['C12', 'T3'],                      # C12 + ws3r turn-rule fence part
    'C12T': ['C12', 'T3_15_30'],                 # C12 + ws3r ws15r ws30r turn-rule fence part
    'C47T': ['C47', 'T5'],                       # C47 + turn on ws15r ws30r too (line set grows: not the C47 slot)
}


def parts():
    import h10 as H
    import h10x as X
    import h10y as Y
    import i52
    for name, lines in PARTS.items():
        out = {}
        for k in ('1min', '3min'):
            d = R2.quiet(H.load, k)
            if lines is None:
                i, kk = i52.gen(d)
            else:
                i, kk, r, v, l = Y.ex_rows(d, lines, rule='turn')
                m = X.beyond(d, i, kk)
                i, kk = i[m], kk[m]
            out[k] = R2.pack(d, sorted(set(zip(i.tolist(), kk.tolist()))))
        R2.put(name, out)


def unions():
    for name, mem in UNIONS.items():
        Z = [json.load(open(MY + '/xc/%s.json' % m)) for m in mem]
        out = {}
        for k in ('1min', '3min'):
            assert len({(z[k]['ts0'], z[k]['n']) for z in Z}) == 1, (name, k, 'members do not line up')
            S = sorted({(r, q) for z in Z for r, q in zip(z[k]['rows'], z[k]['kinds'])})
            out[k] = {'rows': [r for r, _ in S], 'kinds': [q for _, q in S], 'ends': None,
                      'ts0': Z[0][k]['ts0'], 'n': Z[0][k]['n']}
        R2.put(name, out)


if __name__ == '__main__':
    parts() if sys.argv[1] == 'PARTS' else unions()

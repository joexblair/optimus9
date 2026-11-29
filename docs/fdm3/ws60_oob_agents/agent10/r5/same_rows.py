"""round 5 (agent10): are my fresh rows the same (ts_utc, kind) pairs as the other agents' stored builds? Read only.

python3 -B r5/same_rows.py      -> r5/same_rows.md

Mine: agent10/xc/<ID>.json (rows = known-row index, kinds), rebuilt fresh this round (r4/r4_build.py PARTS / UNIONS
after xc_dump.py / r2_dump.py). Theirs: stored (ts_utc, kind) lists. Only rows inside the window (ts >= 2026-09-28
00:00:00) are compared.
"""
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ROOT)
import data as D  # noqa: E402

MY = ROOT + '/agent10/xc'
W0 = '2026-09-28 00:00:00'
TS = {k: D.load(k)['ts_utc'] for k in ('1min', '3min')}


def mine(name):
    z = json.load(open('%s/%s.json' % (MY, name)))
    out = {}
    for k in ('1min', '3min'):
        ts = TS[k]
        out[k] = {(ts[r], q) for r, q in zip(z[k]['rows'], z[k]['kinds']) if ts[r] >= W0}
    return out


def pairs(lst):
    return {(t, q) for t, q in lst if t >= W0}


def a01(*parts):           # agent01/r4/preds/<part>.json : {table: [[ts, kind], ...]}
    out = {'1min': set(), '3min': set()}
    for p in parts:
        z = json.load(open('%s/agent01/r4/preds/%s.json' % (ROOT, p)))
        for k in out:
            out[k] |= pairs(z[k])
    return out


def a02(*parts):
    out = {'1min': set(), '3min': set()}
    for p in parts:
        z = json.load(open('%s/agent02/chat4/preds/%s.json' % (ROOT, p)))
        for k in out:
            out[k] |= pairs(z[k])
    return out


def a05(name):
    z = json.load(open(ROOT + '/agent05/r4_new.json'))[name]
    return {k: pairs(z[k]) for k in ('1min', '3min')}


def a08(*parts):
    out = {'1min': set(), '3min': set()}
    for p in parts:
        z = json.load(open('%s/agent08/capt4/%s.json' % (ROOT, p)))
        for k in out:
            ts = TS[k]            # agent08 stores row indices on data.py's load
            out[k] |= pairs([(ts[r], q) for r, q in z[k]['preds']])
    return out


CHECKS = [
    # (my id, candidate it is, their build label, loader)
    ('U2', 'C80 / C83 / C90 / C93', 'agent01 C16 + C41c + MYTL:5 lines + agent02 C1',
     lambda: {k: a01('C16', 'C41c', 'MYTL:ws3r,ws5r,ws10r,ws15r,ws30r')[k] | a02('C1')[k] for k in TS}),
    ('U2', 'C80 / C83 / C90 / C93', 'agent02 C1 + C16 + C41c + T5', lambda: a02('C1', 'C16', 'C41c', 'T5')),
    ('C56T', 'C81 / C84 / C86 / C88 / C91 / C94 / C96', 'agent01 C56 + MYTL:ws3r', lambda: a01('C56', 'MYTL:ws3r')),
    ('C56T', 'C81 / ...', 'agent05 r4_new NEW1', lambda: a05('NEW1')),
    ('C12T', 'C82 / C85 / C87 / C92 / C95', 'agent01 C12 + MYTL:ws3r,ws15r,ws30r',
     lambda: a01('C12', 'MYTL:ws3r,ws15r,ws30r')),
    ('C12T', 'C82 / ...', 'agent02 C12 + T3_15_30', lambda: a02('C12', 'T3_15_30')),
    ('C12T3', 'C89 / C97', 'agent05 r4_new NEW2', lambda: a05('NEW2')),
    ('C78', 'C78', 'agent05 r4_new C78', lambda: a05('C78')),
    ('C79', 'C79', 'agent05 r4_new C79', lambda: a05('C79')),
    ('T5', 'turn part, five lines', 'agent08 capt4 TL_ws3r-ws5r-ws10r-ws15r-ws30r',
     lambda: a08('TL_ws3r-ws5r-ws10r-ws15r-ws30r')),
]


def main():
    lines = ['| my id | candidate | their build | 1min pairs mine / theirs / different | 3min pairs mine / theirs / different |',
             '|---|---|---|---|---|']
    for my, cid, lab, f in CHECKS:
        M = mine(my)
        try:
            T = f()
        except Exception as e:  # noqa: BLE001
            lines.append('| %s | %s | %s | error %s | |' % (my, cid, lab, e))
            continue
        cells = ['%d / %d / %d' % (len(M[k]), len(T[k]), len(M[k] ^ T[k])) for k in ('1min', '3min')]
        lines.append('| %s | %s | %s | %s | %s |' % (my, cid, lab, cells[0], cells[1]))
    txt = '\n'.join(lines) + '\n'
    open(ROOT + '/agent10/r5/same_rows.md', 'w').write(txt)
    print(txt)


if __name__ == '__main__':
    main()

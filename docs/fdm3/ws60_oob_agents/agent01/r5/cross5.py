"""round 5: are the round-4 ids of one rule the same rows? My union of fresh members (score5.py) against each other
author's own stored dump of the same rule, compared on the SCORED rows (window rows up to the last event, h2.evaluate).

Rules and the ids that carry them:
  C78 = C54 + turn on ws3r ws5r ws10r          (agent05)
  C79 = C65 + turn on ws3r ws10r ws15r ws30r   (agent05)
  C80 = C54 + turn on all five lines           C80 C83 C90 C93
  C81 = C56 + turn on ws3r                     C81 C84 C86 C88 C91 C94 C96
  C82 = C12 + turn on ws3r ws15r ws30r         C82 C85 C87 C92 C95
  C89 = C12 + turn on ws3r                     C89 C97
python3 -B cross5.py  -> cross5.txt
"""
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ROOT + '/agent01/r5')
import score5 as S  # noqa: E402

A = lambda p: os.path.join(ROOT, p)


def ld(path, key=None):
    r = json.load(open(A(path)))
    return r[key] if key else r


def to_ix(d, v):
    """any author's format -> set of (row, kind)"""
    ix = {str(s): i for i, s in enumerate(d['ts_utc'])}
    ms = {int(x): i for i, x in enumerate(d['ts_ms'])}
    if isinstance(v, dict) and 'rows' in v:
        return {(int(r), k) for r, k in zip(v['rows'], v['kinds'])}
    if isinstance(v, dict) and 'preds' in v:
        v = v['preds']
    out = set()
    for t, k in v:
        k = {'trough': 'over77', 'peak': 'under23', 1: 'over77', -1: 'under23'}.get(k, k)
        if isinstance(t, str):
            out.add((ix[t], k))
        elif t > 10 ** 11:
            out.add((ms[int(t)], k))
        else:
            out.add((int(t), k))
    return out


def union(k, parts):
    d = S.dget(k)
    P = set()
    for p in parts:
        P |= to_ix(d, p[k] if not callable(p) else p(k))
    return P


def scored(k, P):
    d = S.dget(k)
    s = S.h2.evaluate(d, sorted(P))
    return {(t, kind) for t, kind, ok, q in s['_S']}, s['correct'], s['predictions']


a02 = lambda n: ld('agent02/chat4/preds/%s.json' % n)
a03 = lambda n: ld('agent03/chat4/auth_%s.json' % n)
a06 = lambda f, n: ld('agent06/r4/preds_%s.json' % f, n)
a08 = lambda n: ld('agent08/capt4/%s.json' % n)
a10 = lambda n: ld('agent10/xc/%s.json' % n)
a05 = lambda n: ld('agent05/r4_new.json', n)

OTHERS = {
    'C78': [('agent05 r4_new C78', [a05('C78')]), ('agent10 xc/C78', [a10('C78')]),
            ('agent03 C1+C16+C41c+A10i52', [a03('C1'), a03('C16'), a03('C41c'), a03('A10i52')]),
            ('agent06 C1+C16+C41c+T52', [a06('a01', 'C1'), a06('a04r', 'C16'), a06('a04c', 'C41c'), a06('a10t', 'T52')]),
            ('agent08 C1+C16+C41c+A10i52', [a08('C1'), a08('C16'), a08('C41c'), a08('A10i52')])],
    'C79': [('agent05 r4_new C79', [a05('C79')]), ('agent10 xc/C79', [a10('C79')]),
            ('agent03 C65+T4', [a03('C65'), a03('T4')]),
            ('agent06 C52+C41c+T4', [a06('a01', 'C52'), a06('a04c', 'C41c'), a06('a10t', 'T4')]),
            ('agent08 A01NEW2+C41c+T4', [a08('A01NEW2'), a08('C41c'), a08('T4')])],
    'C80': [('agent02 C83 = C1+C16+C41c+T5', [a02('C1'), a02('C16'), a02('C41c'), a02('T5')]),
            ('agent03 C1+C16+C41c+TL5', [a03('C1'), a03('C16'), a03('C41c'), a03('TL5')]),
            ('agent06 C90 = C1+C16+C41c+T5', [a06('a01', 'C1'), a06('a04r', 'C16'), a06('a04c', 'C41c'), a06('a10t', 'T5')]),
            ('agent08 C93 = C1+C16+C41c+TL5', [a08('C1'), a08('C16'), a08('C41c'), a08('TL_ws3r-ws5r-ws10r-ws15r-ws30r')]),
            ('agent10 xc/U2', [a10('U2')])],
    'C81': [('agent02 C84 = C56+T3', [a02('C56'), a02('T3')]),
            ('agent03 C86 = C56+T3', [a03('C56'), a03('T3')]),
            ('agent05 C88 = r4_new NEW1', [a05('NEW1')]),
            ('agent06 C91 = C56+T1', [a06('a04c', 'C56'), a06('a10t', 'T1')]),
            ('agent08 C94 = C48c4+TL_ws3r', [a08('C48c4'), a08('TL_ws3r')]),
            ('agent10 C96 = xc/C56T', [a10('C56T')])],
    'C82': [('agent02 C85 = C12+T3_15_30', [a02('C12'), a02('T3_15_30')]),
            ('agent03 C87 = C12+T3q', [a03('C12'), a03('T3q')]),
            ('agent06 C92 = C12+T3a', [a06('a03', 'C12'), a06('a10t', 'T3a')]),
            ('agent08 C95 = C12+TL_ws3r-ws15r-ws30r', [a08('C12'), a08('TL_ws3r-ws15r-ws30r')]),
            ('agent10 xc/C12T', [a10('C12T')])],
    'C89': [('agent05 C89 = r4_new NEW2', [a05('NEW2')]), ('agent10 C97 = xc/C12T3', [a10('C12T3')])],
}

if __name__ == '__main__':
    lines = ['| rule (lowest id) | other build | table | scored rows mine | scored rows other | C/P other | identical |',
             '|---|---|---|---|---|---|---|']
    for cid, L in OTHERS.items():
        for name, parts in L:
            for k in ('1min', '3min'):
                mine, c1, p1 = scored(k, S.preds(cid, k))
                try:
                    oth, c2, p2 = scored(k, union(k, parts))
                    same = 'yes' if mine == oth else 'no (%d only mine, %d only other)' % (len(mine - oth), len(oth - mine))
                    lines.append('| %s | %s | %s | %d | %d | %d/%d | %s |' % (cid, name, k, len(mine), len(oth), c2, p2, same))
                except Exception as e:
                    lines.append('| %s | %s | %s | %d | - | - | error %s |' % (cid, name, k, len(mine), e))
    txt = '\n'.join(lines)
    open(A('agent01/r5/cross5.txt'), 'w').write(txt + '\n')
    print(txt)

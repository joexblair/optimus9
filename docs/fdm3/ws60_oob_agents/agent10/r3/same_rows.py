"""round 3: is every author's saved NEW1 / C41c / C56-C59 dump the same (ts, kind) set, in the window, as my re-run?
Read only: it reads other agents' saved json files and my own xc dumps; it writes nothing.
python3 -B r3/same_rows.py
"""
import json
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D

R = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/'
TS = {k: [str(s) for s in D.load(k)['ts_utc']] for k in ('1min', '3min')}
MS = {}
for k in TS:
    d = D.load(k)
    MS[k] = {int(m): str(s) for m, s in zip(d['ts_ms'], d['ts_utc'])} if 'ts_ms' in d else {}
W0 = '2026-09-28 00:00:00'


def norm(k, x):
    t, q = x[0], x[1]
    if isinstance(t, int) and t > 10 ** 11:
        t = MS[k][t]
    elif isinstance(t, int):
        t = TS[k][t]
    q = {1: 'over77', -1: 'under23'}.get(q, q)
    return (t, q)


def mine(name):
    z = json.load(open(R + 'agent10/xc/%s.json' % name))
    return {k: {(TS[k][r], q) for r, q in zip(z[k]['rows'], z[k]['kinds']) if TS[k][r] >= W0} for k in TS}


def theirs(path, key=lambda z, k: z[k]):
    z = json.load(open(R + path))
    return {k: {norm(k, x) for x in key(z, k) if norm(k, x)[0] >= W0} for k in TS}


def cmp(label, a, b):
    print('| %s | %s |' % (label, ' | '.join('%d vs %d, %s' % (len(a[k]), len(b[k]), 'same' if a[k] == b[k] else
                                                     'DIFF %d/%d' % (len(a[k] - b[k]), len(b[k] - a[k]))) for k in TS)))


if __name__ == '__main__':
    U = mine('U61c'); C41c = mine('C41c'); A2 = mine('A01NEW2')
    print('| dump | 1min (mine vs theirs) | 3min |\n|---|---|---|')
    cmp('agent01 r2/preds/C41c (C65 part B)', C41c, theirs('agent01/r2/preds/C41c.json'))
    c65 = {k: A2[k] | theirs('agent01/r2/preds/C41c.json')[k] for k in TS}
    cmp('C65 = agent01 NEW2 fn + its C41c', U, c65)
    cmp('agent02 chat2/preds/NEW1a (C66)', U, theirs('agent02/chat2/preds/NEW1a.json'))
    cmp('agent03 chat2/auth_C41c (C67 part B)', C41c, theirs('agent03/chat2/auth_C41c.json'))
    cmp('agent04 chat2/preds/C61c (C68)', U, theirs('agent04/chat2/preds/C61c.json'))
    cmp('agent07 r2/preds/C41c (C72 part B)', C41c, theirs('agent07/r2/preds/C41c.json'))
    cmp('agent07 r2/preds/A01NEW2 (C72 part A)', A2, theirs('agent07/r2/preds/A01NEW2.json'))
    cmp('agent08 capt/C41c preds (C73 part B)', C41c, theirs('agent08/capt/C41c.json', lambda z, k: z[k]['preds']))
    for p in ('agent08/capt/A01NEW2.json',):
        try:
            cmp('agent08 capt/A01NEW2 (C73 part A)', A2, theirs(p, lambda z, k: z[k]['preds'] if isinstance(z[k], dict) else z[k]))
        except Exception as e:
            print('| agent08 capt/A01NEW2 | unread: %s | |' % e)
    a4 = theirs('agent04/chat2/preds/C61c.json')
    cmp('C56 (agent04) vs C59 (agent08), my dumps', mine('C48c4'), mine('C48c8'))

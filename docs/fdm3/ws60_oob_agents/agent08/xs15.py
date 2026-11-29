"""agent08 chat round 4: my turn parts and new unions against other agents' stored round-4 dumps (read only).
(ts_utc, kind) pairs, compared inside the window.  python3 -B xs15.py"""
import json
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402
from xs7 import U, T  # noqa: E402
A = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/'


def mine(*m):
    u = U(*m); out = {}
    for k in T:
        d = xs.get(k)[0]
        out[k] = set((str(d['ts_utc'][t]), s) for t, s in u[k] if d['in_window'][t])
    return out


def theirs(path, key=None):
    z = json.load(open(path))
    if key:
        z = z[key]
    out = {}
    for k in T:
        d = xs.get(k)[0]
        first = str(d['ts_utc'][d['in_window'].argmax()])
        out[k] = set((str(q[0]), q[1]) for q in z[k] if str(q[0]) >= first)
    return out


CK = [(('TL:ws3r',), A + 'agent01/r4/preds/MYTL:ws3r.json', None),
      (('TL:ws3r,ws15r,ws30r',), A + 'agent01/r4/preds/MYTL:ws3r,ws15r,ws30r.json', None),
      (('TL:ws3r,ws5r,ws10r,ws15r,ws30r',), A + 'agent01/r4/preds/MYTL:ws3r,ws5r,ws10r,ws15r,ws30r.json', None),
      (('TL:ws3r',), A + 'agent02/chat4/preds/T3.json', None),
      (('TL:ws3r,ws15r,ws30r',), A + 'agent02/chat4/preds/T3_15_30.json', None),
      (('TL:ws3r,ws5r,ws10r,ws15r,ws30r',), A + 'agent02/chat4/preds/T5.json', None),
      (('C48c4', 'TL:ws3r'), A + 'agent05/r4_new.json', 'NEW1'),
      (('C12', 'TL:ws3r'), A + 'agent05/r4_new.json', 'NEW2'),
      (('C1', 'C16', 'C41c', 'A10i52'), A + 'agent05/r4_new.json', 'C78'),
      (('A01NEW2', 'C41c', 'T4'), A + 'agent05/r4_new.json', 'C79')]
print('| my build | their file | pairs 1min (mine / theirs) | pairs 3min (mine / theirs) | in one and not the other 1min / 3min |')
print('|---|---|---|---|---|')
for m, p, key in CK:
    try:
        b = theirs(p, key)
    except Exception as e:  # noqa: BLE001
        print('| %s | %s | read failed: %s | | |' % (' + '.join(m), p.replace(A, ''), e)); continue
    a = mine(*m)
    print('| %s | %s%s | %d / %d | %d / %d | %d / %d |' % (' + '.join(m), p.replace(A, ''), (' ' + key) if key else '',
          len(a['1min']), len(b['1min']), len(a['3min']), len(b['3min']), len(a['1min'] ^ b['1min']), len(a['3min'] ^ b['3min'])))

"""round 2: the full-table builds (r2_full/) against the round-1 extractions, row by row (both tables)."""
import json, os, sys
sys.dont_write_bytecode = True
R = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
def mine(cid, k):
    z = json.load(open('r2_full/%s_%s_full.json' % (cid, k)))
    return set((r[2], r[1]) for r in z['P']), z
def r1(cid, k, ts):
    z = json.load(open('preds/%s.json' % cid)); return set((str(ts[a]), b) for a, b in z[k]['P'])
def a04(cid, k):
    z = json.load(open(R + '/agent04/chat1/preds/%s.json' % cid)); return set((a, b) for a, b, *_ in z[k])
def a03(k):
    import numpy as np
    z = json.load(open(R + '/agent03/chat1/mine_NEW1.json'))
    return set((ms, b) for ms, b in z[k])
def a08(k):
    z = json.load(open(R + '/agent08/capt/C48c.json')); return z[k]['preds']
import numpy as np
for k in ('1min', '3min'):
    ts = np.load(R + '/agent09/cache_%s.npz' % k)['ts_utc']; ms = np.load(R + '/agent09/cache_%s.npz' % k)['ts_ms']
    t2ms = dict(zip(ts.astype(str), ms.tolist()))
    for cid, ref in (('C1', 'C1'), ('C11', 'C11'), ('C12', 'C12'), ('C13', 'C13'), ('C16', 'C16'), ('C41', 'C41'), ('C46', 'C46'),
                     ('C47', 'C47'), ('C48', 'C48'), ('C51', 'A01NEW1'), ('C52', 'A01NEW2')):
        a, _ = mine(cid, k); b = r1(ref, k, ts)
        print(k, cid, 'rows', len(a), 'round-1 extraction', len(b), 'equal' if a == b else 'DIFF %d' % len(a ^ b))
    for cid in ('C41c', 'C48c'):
        a, _ = mine(cid, k); b = a04(cid, k)
        print(k, cid, 'rows', len(a), 'agent04 preds', len(b), 'equal' if a == b else 'DIFF %d' % len(a ^ b))
    a, _ = mine('C53', k); b = a03(k); a2 = set((t2ms[t], q) for t, q in a)
    print(k, 'C53 rows', len(a), 'agent03 mine_NEW1', len(b), 'equal' if a2 == b else 'DIFF %d' % len(a2 ^ b))
    p8 = a08(k); print(k, 'agent08 C48c preds sample', str(p8)[:120])

"""HIS 1129 *"let's look at the ~15% that failed the prediction"*: every wrong call of the five on the test weeks, by the gap
it fell in, and whether ws60r crossed the called level (77 up / 23 down) between the call and the event that came
(a cross the 50-crossed rule does not count). Usage: python3 wrong_calls.py 1min|3min"""
import sys, io, json
sys.path[:0] = ['/home/joe/thecodes/docs/fdm3/ws60_oob_agents/holdout', '/home/joe/thecodes/docs/fdm3/ws60_oob_agents', '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/scribe', '/home/joe/thecodes']
_o = sys.stdout; sys.stdout = io.StringIO()
import holdout as H
import data as D
import mine as M
sys.stdout = _o
import numpy as np
k = sys.argv[1]
d = H.load_holdout(k)
M.DAYS = H.DAYS_H
w = d['ws60r']; ts = d['ts_utc']; ev_i = d['ev_i']; ev_k = d['ev_k']
print('O U labels', M.O, M.U)
# every cross of 77 up / 23 down (raw)
up77 = np.flatnonzero((w[:-1] <= 77.0) & (w[1:] > 77.0)) + 1
dn23 = np.flatnonzero((w[:-1] >= 23.0) & (w[1:] < 23.0)) + 1
out = {}
for cid in H.CANDS:
    P = sorted({(int(r), q) for r, q in M.CANDS[cid](d) if d['in_window'][int(r)]})
    rec = []
    for r, q in P:
        j = int(np.searchsorted(ev_i, r, side='right'))
        if j >= len(ev_i):
            continue
        ok = ev_k[j] == q
        cr = up77 if q == M.O else dn23
        hit = cr[(cr > r) & (cr <= ev_i[j])]
        rec.append(dict(r=r, q=q, j=j, ok=bool(ok), crossed=bool(len(hit)), first_cross=(ts[hit[0]] if len(hit) else None),
                        above50=bool(w[r] > 50)))
    out[cid] = rec
json.dump({'ts_ev': [ts[i] for i in ev_i], 'k_ev': list(ev_k), 'rec': out,
           'ts': list(ts), 'w': [round(x, 2) for x in w]}, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/holdout/wrong_%s.json' % k, 'w'))
# 1. the 09-03 stretch: gap to event 2
print('\n## calls in the gap 09-03 03:00 -> 09-04 00:00 (event 2)')
for cid, rec in out.items():
    g = [x for x in rec if x['j'] == 1]
    o = [x for x in g if x['q'] == M.O]; u = [x for x in g if x['q'] == M.U]
    print(cid, 'over77 calls', len(o), (ts[o[0]['r']], ts[o[-1]['r']]) if o else '', 'under23 calls', len(u), (ts[u[0]['r']], ts[u[-1]['r']]) if u else '')
    if o:
        print('   over77 call rows:', ', '.join(ts[x['r']][11:16] for x in o))
    if u:
        print('   under23 call rows:', ', '.join(ts[x['r']][11:16] for x in u))
# 2. all wrong calls: crossed-the-called-level split
print('\n## wrong calls: did ws60r cross the called level (77 up / 23 down) between the call and the event that came')
for cid, rec in out.items():
    wr = [x for x in rec if not x['ok']]
    c = sum(x['crossed'] for x in wr)
    print(cid, 'calls', len(rec), 'wrong', len(wr), 'crossed', c, 'not crossed', len(wr) - c)
# 3. per gap
print('\n## per gap with a wrong call: event before, event, wrong calls per rule (crossed / not crossed)')
gaps = sorted({x['j'] for rec in out.values() for x in rec if not x['ok']})
for j in gaps:
    row = [ts[ev_i[j-1]] if j else '-', ev_k[j-1] if j else '-', ts[ev_i[j]], ev_k[j]]
    for cid, rec in out.items():
        wr = [x for x in rec if (not x['ok']) and x['j'] == j]
        cc = sum(x['crossed'] for x in wr)
        row.append('%d (%d/%d)' % (len(wr), cc, len(wr) - cc) if wr else '0')
    # uncounted crosses in the gap
    lo = ev_i[j-1] if j else 0
    u77 = [ts[i][5:16] for i in up77 if lo < i < ev_i[j]]
    d23 = [ts[i][5:16] for i in dn23 if lo < i < ev_i[j]]
    mn = w[lo:ev_i[j]].min(); mx = w[lo:ev_i[j]].max()
    row.append('up77: %s' % (u77[0] + ('..+%d' % (len(u77)-1) if len(u77) > 1 else '') if u77 else '-'))
    row.append('dn23: %s' % (d23[0] + ('..+%d' % (len(d23)-1) if len(d23) > 1 else '') if d23 else '-'))
    row.append('%.2f..%.2f' % (mn, mx))
    print(' | '.join(map(str, row)))

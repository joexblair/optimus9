"""round 2, test N follow-up: the 5 failing C41c neighbours of test N (sens.py T3) - are their wrong calls unarmed?
Each wrong call of C54's neighbour is listed with whether its kind is armed at T (h5.armed: over77 armed when ws60r has
been under 50 since its last cross over 77; under23 armed when ws60r has been over 50 since its last cross under 23).
Then C54 = C1 + C16 + arm_filter(C41c variant) is scored on all 15 variants (agent04's R2-A reading, on my wider knob set).
python3 -B sens_arm.py"""
import sys, os, json, contextlib, io
sys.dont_write_bytecode = True
A1 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01'
sys.path.insert(0, A1 + '/r2'); sys.path.insert(1, A1); sys.path.insert(2, A1 + '/r1')
with contextlib.redirect_stdout(io.StringIO()):
    import h2, h5, score2 as S, sens as T
SENS = A1 + '/r2/preds/sens'
dd = {k: S.dget(k) for k in ('1min', '3min')}
idx = {k: {str(s): i for i, s in enumerate(dd[k]['ts_utc'])} for k in dd}
C1 = {k: S.src_preds('C1', k) for k in dd}; C16 = {k: S.src_preds('C16', k) for k in dd}
tags = ['base'] + sorted(f[5:-5] for f in os.listdir(SENS) if f.startswith('C41c_') and f != 'C41c_base.json')
print('| C41c variant | wrong calls of C54 (ts, kind, ws60r, armed) | C54 with C41c armed only: gaps with a wrong 1min / 3min | events | mean17 1min / 3min | lead #2 | holds |')
print('|---|---|---|---|---|---|---|')
res = []
for t in tags:
    g = json.load(open(os.path.join(SENS, 'C41c_%s.json' % t)))
    wr, P2 = [], {}
    for k in dd:
        d = dd[k]; a = h5.armed(d)
        V = [(idx[k][ts], kk) for ts, kk in g[k]]
        P = sorted(set(C1[k]) | set(C16[k]) | set(V))
        s = h2.evaluate(d, P)
        for tt, kind, ok, q in s['_S']:
            if not ok:
                wr.append('%s %s %s %.1f %s' % (k, d['ts_utc'][tt], kind, d['ws60r'][tt], 'armed' if a[kind][tt] else 'UNARMED'))
        P2[k] = sorted(set(C1[k]) | set(C16[k]) | set(h5.arm_filter(d, V)))
    r = T.row(t, T.sc(P2))
    res.append(r)
    print('| %s | %s | %d / %d | %d / %d | %.1f / %.1f | %s / %s | %s |' % (t, '; '.join(wr) or '-', r['wg'][0], r['wg'][1], r['ev'][0], r['ev'][1], r['m17'][0], r['m17'][1], r['lead#2'][0], r['lead#2'][1], 'yes' if r['holds'] else 'no'))
print('holds on %d of %d neighbours' % (sum(x['holds'] for x in res[1:]), len(res) - 1))

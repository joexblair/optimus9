"""round 4 (agent05): knob test on the turn rule's dp (agent10's 10 points) for C56 + turn ws3r and C12 + turn ws3r,
and C13 + turn ws3r for the slot-5 comparison.  python3 -B r4_dp.py  (builds: r2_build.py A10i52dp:<dp>:ws3r in r4preds)
Bar (set before the run): at every dp, the wrong-call count is not above the base id's and 17 / 17 events, both tables.
"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05')
import r4_score as Q  # noqa: E402
import h5n  # noqa: E402

D_ = {w: h5n.load(w) for w in ('1min', '3min')}
base = {(b, w): Q.evaluate(D_[w], w, (m,), ('ws3r',)) for b, m in (('C56', 'C48c4'), ('C12', 'C12'), ('C13', 'C13')) for w in D_}
print('| union | dp | 1min C/P (base wrong) | 3min C/P (base wrong) | ev 1m / 3m | lead17 1m / 3m | run17 1m / 3m | bar |')
print('|---|---|---|---|---|---|---|---|')
for b, m in (('C56', 'C48c4'), ('C12', 'C12'), ('C13', 'C13')):
    for dp in ('5', '7.5', '10', '12.5', '15', '20'):
        t = 'A10i52L:ws3r' if dp == '10' else 'A10i52dp:%s:ws3r' % dp
        r = {w: Q.evaluate(D_[w], w, (m, t), ('ws3r',)) for w in D_}
        ok = all(r[w]['P'] - r[w]['C'] <= base[(b, w)]['P'] - base[(b, w)]['C'] and r[w]['ev'] == 17 for w in D_)
        print('| %s + turn ws3r | %s | %d/%d (%d) | %d/%d (%d) | %d / %d | %.1f / %.1f | %.1f / %.1f | %s |' % (
            b, dp, r['1min']['C'], r['1min']['P'], base[(b, '1min')]['P'] - base[(b, '1min')]['C'], r['3min']['C'], r['3min']['P'],
            base[(b, '3min')]['P'] - base[(b, '3min')]['C'], r['1min']['ev'], r['3min']['ev'], r['1min']['lead17'],
            r['3min']['lead17'], r['1min']['run17'], r['3min']['run17'], 'holds' if ok else 'FAILS'))

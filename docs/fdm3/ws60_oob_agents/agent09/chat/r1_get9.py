"""round 1: my own candidates C41-C45 into chat/preds/<cid>.json, with h9.run's own numbers (the reported ones)."""
import sys, json, os
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09')
import common as C, h9
import idea100, idea68, idea85
def f47(d):
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=lambda x, kind: h9.ext_lookback(x, kind, d['L2h']))
    return C.preds(C.ext2(d, None, ('ws10r',)), g, d)
def f49(d):
    fn = lambda x, kind: h9.ext_lookback(x, kind, d['L2h'])
    g = C.gate30(d, 10 ** 9, 240, 35, ext_fn=fn); X15 = h9.both(fn, d['ws15r'])
    def deep15(z, dd=None):
        if z['ext'] == 'trough': return True
        q = h9.last_ext_before(X15, z['k'])
        return q is not None and q['ext'] == 'peak' and q['v'] >= 65
    return C.preds(C.ext2(d, None, ('ws10r',)), C.both_and(g, deep15), d)
F = {'C41': idea100.f, 'C42': idea68.f, 'C43': idea85.f, 'C44': f47, 'C45': f49}
for cid, f in F.items():
    out = {}
    for k in ('1min', '3min'):
        d = h9.load(k); P = sorted(set((int(a), b) for a, b in f(d)))
        r = h9.score(d, P)
        out[k] = {'ts0': int(d['ts_ms'][0]), 'n': len(d['ts_ms']), 'P': P,
                  'author': {x: r[x] for x in ('events', 'events_predicted', 'predictions', 'correct', 'median_lead_min')}}
    json.dump(out, open('chat/preds/%s.json' % cid, 'w'))
    print(cid, {k: v['author'] for k, v in out.items()})

"""round 4, causal check of C78's and C79's added parts (agent07/r2/causal_cut.py, the same 15 cuts): the turn-rule
fence parts T52 (agent10 i52.gen), T4 (turn rule on ws3r ws10r ws15r ws30r, h10x.beyond) and T5 (on all five lines).
Writes agent07/r4/causal/<builder>.json.  python3 -B cut4.py"""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r2')
import causal_cut as CC
CC.HERE = CC.ROOT + '/agent07/r4'
T = ("sys.path.insert(0, ROOT + '/agent10')\nimport h10, h10x as X, h10y as Y\n"
     "def F(k):\n    d = h10.load(k); i, kk, r, v, l = Y.ex_rows(d, %r, rule='turn')\n"
     "    m = X.beyond(d, i, kk)\n    return d, list(zip(i[m].tolist(), kk[m].tolist()))")
CC.B.update({
    'T52': "sys.path.insert(0, ROOT + '/agent10')\nimport h10, i52 as M\nF = lambda k: (h10.load(k), list(zip(*M.gen(h10.load(k)))))",
    'T4': T % (('ws3r', 'ws10r', 'ws15r', 'ws30r'),),
    'T5': T % (('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'),),
})
if __name__ == '__main__':
    import json
    for b in sys.argv[1:] or ['T52', 'T4', 'T5']:
        rep = CC.run(b)
        full = json.load(open(CC.HERE + '/causal/%s.json' % b))['res']['full']
        dump = json.load(open(CC.HERE + '/preds/%s.json' % b))
        same = {k: sorted(set(map(tuple, full[k]))) == sorted(set(map(tuple, dump[k]))) for k in full}
        print(b, 'control (uncut = dump):', same, ' | '.join('%s full %d, cuts differing %d/%d' % (
            k, r['n_full'], r['cuts_differ'], r['cuts']) for k, r in rep.items()), flush=True)

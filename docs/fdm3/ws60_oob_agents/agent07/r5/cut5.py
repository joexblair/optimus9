"""round 5, causal check of the two added parts I had not cut yet (agent07/r2/causal_cut.py, the same 15 cuts):
T1 (turn rule dp 10 on ws3r, h10x.beyond; C81's / C89's part) and T3a (on ws3r ws15r ws30r; C82's part).
Writes agent07/r5/causal/<builder>.json.  python3 -B cut5.py"""
import json, sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r2')
import causal_cut as CC
CC.HERE = CC.ROOT + '/agent07/r5'
T = ("sys.path.insert(0, ROOT + '/agent10')\nimport h10, h10x as X, h10y as Y\n"
     "def F(k):\n    d = h10.load(k); i, kk, r, v, l = Y.ex_rows(d, %r, rule='turn')\n"
     "    m = X.beyond(d, i, kk)\n    return d, list(zip(i[m].tolist(), kk[m].tolist()))")
CC.B.update({'T1': T % (('ws3r',),), 'T3a': T % (('ws3r', 'ws15r', 'ws30r'),)})
if __name__ == '__main__':
    for b in sys.argv[1:] or ['T1', 'T3a']:
        rep = CC.run(b)
        full = json.load(open(CC.HERE + '/causal/%s.json' % b))['res']['full']
        dump = json.load(open(CC.HERE + '/preds/%s.json' % b))
        same = {k: sorted(set(map(tuple, full[k]))) == sorted(set(map(tuple, dump[k]))) for k in full}
        print(b, 'control (uncut = dump):', same, ' | '.join('%s full %d, cuts differing %d/%d' % (
            k, r['n_full'], r['cuts_differ'], r['cuts']) for k, r in rep.items()), flush=True)

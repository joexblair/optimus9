"""round 1: one table per table (1min / 3min) of every extracted candidate, scored by h9.score.
  all      every prediction: correct/predictions, events predicted, median lead (run reading), gaps holding a wrong call
  inside   only predictions made while 23 <= ws60r[k] <= 77 (the rows where ws60r alone makes no call)
  E1 / E3  the two events the event order cannot give: E1 = 09-28 03:00 under23 (no event before it in the window),
           E3 = 09-29 08:00 over77 (follows the 09-28 16:26 over77). Y = predicted (the last call before it is its kind).
"""
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09')
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat')
import numpy as np
import h9
import r1_score as S


def ev_hits(d, P):
    ev = d['ev']; ei = np.array([e['i'] for e in ev]); ek = [e['kind'] for e in ev]
    by = {}
    for k, kind in sorted(set(P)):
        if not d['in_window'][k]:
            continue
        j = int(np.searchsorted(ei, k, side='right'))
        if j < len(ei):
            by.setdefault(j, []).append((k, kind))
    hit = [j in by and by[j][-1][1] == ek[j] for j in range(len(ev))]
    wrong_gaps = sum(1 for j, L in by.items() if any(q != ek[j] for _, q in L))
    return hit, len(by), wrong_gaps


def row(cid, k):
    d = h9.load(k)
    P = S.load_cid(cid)[k][0]
    w = d['ws60r']
    ins = [(a, b) for a, b in P if 23 <= w[a] <= 77]
    A, I = S.block(d, P), S.block(d, ins)
    hit, ng, wg = ev_hits(d, P)
    hi, ngi, wgi = ev_hits(d, ins)
    return {'cid': cid, 'k': k, 'all': A, 'inside': I, 'gaps': ng, 'wrong_gaps': wg, 'gaps_in': ngi, 'wrong_gaps_in': wgi,
            'E1': hit[0], 'E3': hit[2], 'E1_in': hi[0], 'E3_in': hi[2], 'hits_in': hi}


if __name__ == '__main__':
    ids = sys.argv[1:] or sorted((f[:-5] for f in os.listdir(S.P_DIR)), key=lambda s: int(s[1:]) if s[1:].isdigit() else 999)
    R = {cid: {k: row(cid, k) for k in ('1min', '3min')} for cid in ids}
    json.dump(R, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat/r1_table.json', 'w'))
    print('| id | table | all correct/pred | all events | all lead | gaps with a wrong call | inside correct/pred | inside events | inside lead | inside gaps with a wrong call | E1 | E3 |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in ids:
        for k in ('1min', '3min'):
            r = R[cid][k]; a, i = r['all'], r['inside']
            print('| %s | %s | %d/%d | %d/17 | %s | %d of %d | %d/%d | %d/17 | %s | %d of %d | %s | %s |' % (
                cid, k, a['c'], a['p'], a['ev'], a['lead'], r['wrong_gaps'], r['gaps'], i['c'], i['p'], i['ev'], i['lead'],
                r['wrong_gaps_in'], r['gaps_in'], 'Y' if r['E1'] else '-', 'Y' if r['E3'] else '-'))

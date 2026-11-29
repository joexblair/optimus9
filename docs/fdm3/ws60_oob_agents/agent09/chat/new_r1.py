"""round 1 merged candidates (agent09), scored by h9.run (base at ws60r level, per day, days held) and by lead17.

NEW1 = agent01's round-1 NEW1 OR C41. agent01 NEW1 (agent01/r1/new.py): the fence part on ws3r ws5r ws10r ws15r ws30r
       (an xback extremum known while ws60r < 23 -> over77, > 77 -> under23) + C1's band part (a ws3r extremum with the
       last extrema of ws10r, ws15r, ws30r the same kind AND ws60r's last 60-min seam jump agreeing), every call kept
       only when its kind is armed. C41 = agent09 idea 100 (reads no ws60r). Lines: all six.
NEW2 = agent01's round-1 NEW2 OR C41: the same with the fence part on ws3r ws10r ws15r ws30r. Lines: ws3r ws10r ws15r
       ws30r ws60r.
NEW3 = C41 OR C32 (agent07 idea 95). Neither reads ws60r or the ws60r-to-oob rows. Lines: ws3r ws10r ws15r ws30r.
Base: every stretch trough / peak (h9.ext_stretch) of the line set's lines other than ws60r, at ws60r level.

Run first: python3 chat/r1_a01new.py (agent01 NEW1 / NEW2 from agent01's code), python3 chat/r1_get.py C32.
"""
import json, sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09'); sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat')
import numpy as np
import common as C, h9, idea100, r1_score as S, r1_table as T, r1_lead17 as L17

def from_json(cid):
    z = S.load_cid(cid)
    return lambda d: z[d['k']][0]

a1, a2, c32 = from_json('A01NEW1'), from_json('A01NEW2'), from_json('C32')
NEW = {'NEW1': (lambda d: sorted(set(a1(d)) | set(idea100.f(d))), ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')),
       'NEW2': (lambda d: sorted(set(a2(d)) | set(idea100.f(d))), ('ws3r', 'ws10r', 'ws15r', 'ws30r')),
       'NEW3': (lambda d: sorted(set(c32(d)) | set(idea100.f(d))), ('ws3r', 'ws10r', 'ws15r', 'ws30r'))}

if __name__ == '__main__':
    res = {}
    for nm, (f, bl) in NEW.items():
        out = h9.run(nm, f, lambda d, bl=bl: C.preds(C.ext2(d, None, bl)))
        res[nm] = {}
        for k in ('1min', '3min'):
            d = h9.load(k); P = f(d); w = d['ws60r']
            ins = [(a, b) for a, b in P if 23 <= w[a] <= 77]
            Lf, wr = L17.per_event(d, P); Li, _ = L17.per_event(d, ins)
            got = [x for x in Lf if x > 0]
            r, b = out[k]
            res[nm][k] = {'correct': r['correct'], 'predictions': r['predictions'], 'events_first': len(got),
                          'events_run': r['events_predicted'], 'median_lead_first': float(np.median(got)),
                          'median_lead_run': r['median_lead_min'], 'lead17': round(float(np.mean(Lf)), 1),
                          'lead17_23_77': round(float(np.mean(Li)), 1), 'wrong_gaps': len(wr), 'days_held': r['days_held'],
                          'base_at_level': b['precision_at_level'], 'per_day': r['per_day']}
            print('   %s %s first-correct: ev %d median %.1f lead17 %.1f (23..77 rows %.1f) wrong gaps %d' % (
                nm, k, len(got), np.median(got), np.mean(Lf), np.mean(Li), len(wr)))
    json.dump(res, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat/new_r1.json', 'w'), default=str, indent=1)

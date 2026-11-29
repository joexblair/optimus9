"""agent03 chat round 1: agent01's round-1 NEW1 / NEW2 re-built from their rule text (chat/round01_agent01.md), to
compare them with my NEW1 event by event. A01N1 = fence part on ws3r ws5r ws10r ws15r ws30r (xback extremum known while
ws60r < 23 -> over77, > 77 -> under23) OR the C1 band part (ws3r extremum, ws10r ws15r ws30r last extrema the same
kind, ws60r's last 60-min seam jump agreeing), the called kind armed. A01N2 = the same with the fence part on ws3r ws10r
ws15r ws30r. python3 chat1_a01new.py"""
import json, sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H
import chat1_score as S
import chat1_mine as M


def build(d, fence_lines):
    w = d['ws60r']; n = d['n']; lb = d['L2h']
    ao, au = M.since_cross_ok(w); J = M.seam_jump(d)
    K = {L: M.latest(n, M.ext_known(d[L], lb))[0] for L in ('ws10r', 'ws15r', 'ws30r')}
    out = set()
    for L in fence_lines:
        for t, k, r in M.ext_known(d[L], lb):
            if k == 'trough' and w[t] < 23 and ao[t]: out.add((t, 'over77'))
            if k == 'peak' and w[t] > 77 and au[t]: out.add((t, 'under23'))
    for t, k, r in M.ext_known(d['ws3r'], lb):
        if all(K[L][t] == k for L in K):
            if k == 'trough' and J[t] > 0 and ao[t]: out.add((t, 'over77'))
            if k == 'peak' and J[t] < 0 and au[t]: out.add((t, 'under23'))
    return sorted(out)


if __name__ == '__main__':
    for cid, fl in (('A01N1', S.L5), ('A01N2', ['ws3r', 'ws10r', 'ws15r', 'ws30r'])):
        P = {'_trig': fl}
        for k in ('1min', '3min'):
            d = H.get(k); P[k] = [(int(d['ts_ms'][t]), kk) for t, kk in build(d, fl)]
        json.dump(P, open(S.DIR + '/mine_%s.json' % cid, 'w'))
    for c in ('A01N1', 'A01N2', 'NEW1', 'C11', 'C1', 'C46', 'C47'):
        o = S.run(c)
        print(S.fmt(c, o))
        for k in ('1min', '3min'):
            print('   %s mean17 %.1f lead/event %s' % (k, o[k]['mean17'], [None if j not in o[k]['first'] else round(o[k]['first'][j]) for j in range(17)]))
    a, b = S.run('A01N1'), S.run('NEW1')
    for k in ('1min', '3min'):
        print(k, 'NEW1 >= A01N1 on', sum(b[k]['first'].get(j, 0) >= a[k]['first'].get(j, 0) for j in range(17)), 'of 17 events;',
              'NEW1 > A01N1 on', [j for j in range(17) if b[k]['first'].get(j, 0) > a[k]['first'].get(j, 0)],
              'NEW1 < A01N1 on', [j for j in range(17) if b[k]['first'].get(j, 0) < a[k]['first'].get(j, 0)])

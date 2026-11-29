"""agent08 chat round 2: base at level (D.base_at_level, split by ws60r above / below 50 only), per day and days held
for the five voted candidates. Base rows: C53 = agent03's own C11 base rows (every R1 extremum of the 5 lines);
C52 = every agent01 xback extremum of ws3r, ws10r, ws15r, ws30r; C56 = agent10's i95.trig rows (every ws3r cross-rule
extremum); C47 / C12 = the authors' base, re-run in round 1 with their own run functions (held_chk.py).
python3 -B xs4.py"""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs
from xs2 import U
from xs3 import base
V = [('C53', ('A03NEW1x',), ('B_C11',), None), ('C47', ('C47',), None, (0.5322, 0.5465)),
     ('C52', ('A01NEW2',), ('B_A01x4',), None), ('C56', ('C48c4',), ('B_i95',), None),
     ('C12', ('C12',), None, (0.5355, 0.5371))]
print('| id | table | C/P | events | median lead | base at level | base above50 / below50 (correct, n) | ' + ' | '.join(xs.DAYS) + ' | held |')
print('|---|---|---|---|---|---|---|' + '---|' * len(xs.DAYS) + '---|')
for cid, mem, bm, ab in V:
    pr = U(*mem)
    for i, k in enumerate(xs.T):
        r = xs.score(k, pr[k])
        if bm:
            rate, per, bc, bn = base(k, U(*bm)[k], pr[k]); pa = '%s / %s' % (per[1], per[0])
        else:
            rate, pa = ab[i], "author's (re-run round 1)"
        held = sum(1 for x in xs.DAYS if r['per_day'][x][1] and r['per_day'][x][0] / r['per_day'][x][1] > rate)
        print('| %s | %s | %d/%d | %d/17 | %s | %.4f | %s | %s | %d/7 |' % (cid, k, r['C'], r['P'], r['ev_any'], r['lead_any'],
              rate, pa, ' | '.join('%d/%d' % tuple(r['per_day'][x]) for x in xs.DAYS), held))

"""round 1: which fence lines carry NEW_A's earlier calls. fence on a subset of the five lines + C1's band part, armed."""
import sys, itertools, numpy as np
sys.dont_write_bytecode=True
sys.path.insert(0,'/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01'); sys.path.insert(0,'/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01/r1')
import h2, h5, new as N, score as S
print('| fence lines | table | C/P | ev | lead | wrong gaps | mean lead over 17 |')
print('|---|---|---|---|---|---|---|')
for r in range(1,6):
    for sub in itertools.combinations(N.L5, r):
        if 'ws3r' not in sub: continue
        for k in ('1min','3min'):
            d=h2.load(k); s=h2.evaluate(d, h5.arm_filter(d, N.fence_on(d, sub)+N.band95(d)))
            wg,ng,per,m17=S.gapstats(d,s)
            print('| %s | %s | %d/%d | %d/17 | %s | %d | %.1f |'%('+'.join(sub),k,s['correct'],s['predictions'],s['events_predicted'],s['median_lead_min'],wg,m17))

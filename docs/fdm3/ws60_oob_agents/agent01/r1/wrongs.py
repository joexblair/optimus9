import sys, json
sys.dont_write_bytecode=True
sys.path.insert(0,'/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01'); sys.path.insert(0,'/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01/r1')
import h2, score as S, h5
for cid in sys.argv[1:]:
    for k in ('1min','3min'):
        d=h2.load(k); s=h2.evaluate(d,S.preds(cid,k,d)); arm=h5.armed(d)
        for t,kind,ok,q in s['_S']:
            if not ok:
                print('| %s | %s | %s | %s | %.1f | %s %s |'%(cid,k,d['ts_utc'][t],kind,d['ws60r'][t],d['ts_utc'][d['ev_all'][q][0]],d['ev_all'][q][1]))

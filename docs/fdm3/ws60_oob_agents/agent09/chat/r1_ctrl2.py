"""round 1: ws60r-only controls (no peak or trough of ws3r..ws30r), every row, and their inside rows (23 <= ws60r <= 77).
CTRL-W     ws60r[k] < 23 -> over77; > 77 -> under23
CTRL-W2h   ws60r[k] < 50 and ws60r < 23 at some row in [k-2h, k] -> over77; mirror (the ws60r part of C8 / C9)
CTRL-Wsx   ws60r[k] < 50 and ws60r < 23 at some row since its last cross under 50 -> over77; mirror (the ws60r part of C36-C40)
CTRL-ARM   over77 armed and under23 not armed -> over77; mirror (armed = agent01 h5.armed: ws60r under 50 since its last
           cross over 77 / over 50 since its last cross under 23)
CTRL-ARMJ  over77 armed and ws60r's last 60-min seam jump > 0 -> over77; under23 armed and jump < 0 -> under23 (the ws60r
           part of C5, without its ws3r / ws10r / ws15r / ws30r reads; both kinds can fire)"""
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09'); sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat')
import numpy as np, h9, r1_score as S
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D
def armed(w):
    n = len(w); ao, au = np.zeros(n, bool), np.zeros(n, bool); o, u = True, True
    for t in range(n):
        if t > 0 and w[t-1] <= 77 < w[t]: o = False
        if t > 0 and w[t-1] >= 23 > w[t]: u = False
        if w[t] < 50: o = True
        if w[t] > 50: u = True
        ao[t], au[t] = o, u
    return ao, au
def last_jump(d):
    s = D.seam_in_row(d, 60); w = d['ws60r']; out = np.full(len(w), np.nan); last = np.nan
    for t in range(len(w)):
        if t > 0 and s[t]: last = w[t] - w[t-1]
        out[t] = last
    return out
def ctrls(d):
    w = d['ws60r']; n = len(w); L = d['L2h']; ao, au = armed(w); j = last_jump(d)
    _, side = h9.side_runs(w)
    lo_since = np.zeros(n, bool); hi_since = np.zeros(n, bool); a = 0
    for t in range(n):
        if t > 0 and side[t] != side[t-1]: a = t
        lo_since[t] = (w[a:t+1] < 23).any(); hi_since[t] = (w[a:t+1] > 77).any()
    C = {}
    C['CTRL-W'] = [(k, 'over77') for k in range(n) if w[k] < 23] + [(k, 'under23') for k in range(n) if w[k] > 77]
    C['CTRL-W2h'] = [(k, 'over77') for k in range(n) if w[k] < 50 and (w[max(0, k-L):k+1] < 23).any()] + \
                    [(k, 'under23') for k in range(n) if w[k] > 50 and (w[max(0, k-L):k+1] > 77).any()]
    C['CTRL-Wsx'] = [(k, 'over77') for k in range(n) if w[k] < 50 and lo_since[k]] + [(k, 'under23') for k in range(n) if w[k] > 50 and hi_since[k]]
    C['CTRL-ARM'] = [(k, 'over77') for k in range(n) if ao[k] and not au[k]] + [(k, 'under23') for k in range(n) if au[k] and not ao[k]]
    C['CTRL-ARMJ'] = [(k, 'over77') for k in range(n) if ao[k] and j[k] > 0] + [(k, 'under23') for k in range(n) if au[k] and j[k] < 0]
    return C
if __name__ == '__main__':
    print('| control | table | all correct/pred | all events | all lead | inside correct/pred | inside events | inside lead |')
    print('|---|---|---|---|---|---|---|---|')
    for k in ('1min', '3min'):
        d = h9.load(k); w = d['ws60r']
        for nm, P in ctrls(d).items():
            ins = [(a, b) for a, b in P if 23 <= w[a] <= 77]
            A, I = S.block(d, P), S.block(d, ins)
            print('| %s | %s | %d/%d | %d/17 | %s | %d/%d | %d/17 | %s |' % (nm, k, A['c'], A['p'], A['ev'], A['lead'], I['c'], I['p'], I['ev'], I['lead']))

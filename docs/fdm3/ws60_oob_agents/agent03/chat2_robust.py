"""agent03 chat round 2, test R1 (a probe, not a candidate): how wide is the 0-wrong band of each seam read that the
0-wrong candidates rest on? One knob moved at a time, every other part is the author's own code.
QUESTION: C54, NEW1 (= C52 | C41c) and C53 each have 0 wrong calls because of one seam read picked on this week. Does
the 0 wrong survive a small move of that read?
  C41c  the ws30r and ws15r seam-step blocks: keep when step x sign(kind) >= -s x M (M = the causal running median);
        s in 0.5, 0.75, 1, 1.25, 1.5, 2 and 'off' (no block)
  jump  C1 / C52 band part: a trough needs ws60r's last 60-min seam jump > c, a peak < -c; c in -3 .. +3
  I     C53: ws60r at the last row read <= b min after hh:00 minus the last row read <= a min after it; (a, b) around
        his (5, 10)
BAR (set before the run): a read is 'wide' when every move of one step either side of the author's value keeps 0 wrong
calls on both tables.
python3 chat2_robust.py  (subprocess dumps into chat2/var_*.json, then scores)"""
import json, os, subprocess, sys
import numpy as np
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
ME = ROOT + '/agent03'
sys.path.insert(0, ME)
import chat2_dump as DU

SC41 = [0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 'off']
CJ = [-3, -2, -1, 0, 1, 2, 3]
IW = [(5, 10), (4, 10), (6, 10), (5, 9), (5, 11), (4, 9), (6, 11), (3, 10), (5, 12)]

V41 = '''
sys.path.insert(0, ROOT + '/agent04/chat1')
import importlib.util, h9, s4, idea89, idea80
import numpy as np
sp = importlib.util.spec_from_file_location('c41c', ROOT + '/agent04/chat1/c41_causal.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
def mk(base_f, line, s):
    def f(d):
        J = s4.jump_at(d, line); M = m.run_med(d, line)
        if s == 'off':
            return base_f(d)
        return s4.filt(base_f(d), lambda k, kd: J[k] * s4.kind_sign(kd) >= -s * M[k])
    return f
for s in %r:
    f = mk(mk(idea89.mk(idea80.mk(35)), 'ws30r', s), 'ws15r', s)
    for k in KS:
        d = h9.load(k); P.setdefault('C41c_%%s' %% s, {})[k] = [(int(d['ts_ms'][int(x[0])]), x[1]) for x in f(d)]
''' % (SC41,)
VJ = '''
import h, h2, h5
def fence_on(d, lines):
    w = d['ws60r']; out = []
    for L in lines:
        out += [(t, k) for t, k in h.allext(d, L, 'xback') if (k == 'over77' and w[t] < 23) or (k == 'under23' and w[t] > 77)]
    return out
for c in %r:
    def fj(d, e, T, c=c):
        s = h5.last_step(d, 'ws60r', 60)[T]
        return (e['kind'] == 'trough' and s > c) or (e['kind'] == 'peak' and s < -c)
    band = lambda d: h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj)
    for k in KS:
        d = h2.load(k)
        P.setdefault('C1_%%s' %% c, {})[k] = [(int(d['ts_ms'][t]), kk) for t, kk in h5.arm_filter(d, h5.fence(d) + band(d))]
        P.setdefault('C52_%%s' %% c, {})[k] = [(int(d['ts_ms'][t]), kk) for t, kk in h5.arm_filter(d, fence_on(d, ('ws3r', 'ws10r', 'ws15r', 'ws30r')) + band(d))]
''' % (CJ,)


def dump(name, folder, code):
    p = '%s/chat2/var_%s.json' % (ME, name)
    if os.path.exists(p):
        return json.load(open(p))
    prog = ('import sys, io, os, json\nsys.path.insert(0, %r); sys.path.insert(1, %r)\n' % (ROOT + '/' + folder, ROOT) +
            DU.GUARD + '\nROOT = %r\nKS = ("1min", "3min")\nP = {}\n_o = sys.stdout; sys.stdout = io.StringIO()\n' % ROOT +
            code + '\nsys.stdout = _o\njson.dump(P, open(%r, "w"))\n' % p)
    r = subprocess.run([sys.executable, '-B', '-c', prog], cwd=ME, capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-2000:])
    return json.load(open(p))


if __name__ == '__main__':
    A = dump('c41', 'agent09', V41)
    B = dump('jump', 'agent01', VJ)
    import h3 as H
    import chat1_score as S
    import chat1_seam as Q
    import chat2_score as S2
    import data as D

    def intent_ab(d, a, b):
        s = np.flatnonzero(D.seam_in_row(d, 60)); w = d['ws60r']; ms = D.minutes_since_seam(d, 60)
        sr = D.seam_in_row(d, 60); out = np.full(d['n'], np.nan); cur = np.nan; nk = {}
        for q in s:
            ra = [i for i in range(q, min(q + 15, d['n'])) if ms[i] <= a and (i == q or not sr[i])]
            rb = [i for i in range(q, min(q + 15, d['n'])) if ms[i] <= b and (i == q or not sr[i])]
            if ra and rb and rb[-1] > ra[-1]:
                nk[rb[-1]] = w[rb[-1]] - w[ra[-1]]
        for t in range(d['n']):
            if t in nk:
                cur = nk[t]
            out[t] = cur
        return out

    def rows(d, k, src):
        return S.preds_rows(d, src[k])

    out = []
    for k in ('1min', '3min'):
        d = H.get(k); d['_k'] = k
        c1, c16, c52, c11 = (S2.rows_of(d, c) for c in ('C1', 'C16', 'C52', 'C11'))
        c41c = S2.rows_of(d, 'C41c')
        assert set(rows(d, k, A['C41c_1.0'])) == set(c41c), 'C41c scale 1 != the author dump'
        assert set(rows(d, k, B['C52_0'])) == set(c52) and set(rows(d, k, B['C1_0'])) == set(c1), 'jump 0 != the author dump'
        for s in SC41:
            v = rows(d, k, A['C41c_%s' % s])
            for nm, P in (('C54', sorted(set(c1) | set(c16) | set(v))), ('NEW1', sorted(set(c52) | set(v))), ('C41c', v)):
                x = S.score(d, P, ['ws3r']); out.append(('C41c block x%s' % s, nm, k, x['C'], x['P'], x['wrongep'], x['ev'], float(np.mean(S2.run17(d, P))), x['first'].get(2)))
        for c in CJ:
            v1, v52 = rows(d, k, B['C1_%s' % c]), rows(d, k, B['C52_%s' % c])
            for nm, P in (('C54', sorted(set(v1) | set(c16) | set(c41c))), ('NEW1', sorted(set(v52) | set(c41c)))):
                x = S.score(d, P, ['ws3r']); out.append(('jump > %+d' % c, nm, k, x['C'], x['P'], x['wrongep'], x['ev'], float(np.mean(S2.run17(d, P))), x['first'].get(2)))
        for a, b in IW:
            P = Q.filt(d, c11, intent_ab(d, a, b))
            x = S.score(d, P, ['ws3r']); out.append(('I (%d, %d)' % (a, b), 'C53', k, x['C'], x['P'], x['wrongep'], x['ev'], float(np.mean(S2.run17(d, P))), x['first'].get(2)))
    json.dump(out, open(ME + '/chat2/robust.json', 'w'))
    keys = []
    for r in out:
        if (r[0], r[1]) not in keys:
            keys.append((r[0], r[1]))
    print('| read | candidate | 1min C/P | wrong gaps 1m | ev 1m | run17 1m | #2 lead 1m | 3min C/P | wrong gaps 3m | ev 3m | run17 3m | #2 lead 3m |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for kk in keys:
        a = [r for r in out if (r[0], r[1]) == kk and r[2] == '1min'][0]; b = [r for r in out if (r[0], r[1]) == kk and r[2] == '3min'][0]
        f = lambda r: '%d/%d | %d | %d | %.1f | %s' % (r[3], r[4], r[5], r[6], r[7], '-' if r[8] is None else '%.0f' % r[8])
        print('| %s | %s | %s | %s |' % (kk[0], kk[1], f(a), f(b)))

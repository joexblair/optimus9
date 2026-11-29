"""round 2: two merged candidates that make a non-causal round-1 union causal by swapping C41 for C41c.

  NEW1 = every call of C52 (agent01 round-1 NEW2) OR of C41c   -> C61 (agent09) with C41's whole-window medians replaced
         by agent04's running medians. Lines ws3r ws10r ws15r ws30r ws60r (C1's set).
  NEW2 = every call of C32 (agent07 idea 95) OR of C41c         -> C58 / C62 made causal. Lines ws3r ws10r ws15r ws30r,
         no ws60r read (agent07's reading of "based on the other lines").
Base at level (h2.base_level -> D.base_at_level per kind): the union of the members' base rows. NEW1: every xback
extremum of ws3r ws10r ws15r ws30r (C52's base) + every ws3r / ws10r stretch extremum (agent09 idea68.b). NEW2: every
rise-rule extremum of ws3r ws10r ws15r (agent07) + idea68.b.
Neighbour test (sens.py bar): NEW1 over T1 (C52's jump, 6) + T3 (C41c's knobs, 14); NEW2 over T3.
python3 -B new2.py
"""
import contextlib
import io
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
A1 = ROOT + '/agent01'
for p in (A1 + '/r2', A1, A1 + '/r1', ROOT):
    sys.path.append(p)
with contextlib.redirect_stdout(io.StringIO()):
    import h
    import h2
    import h5
    import new as N
    import score2 as S
    import sens as T

PR = A1 + '/r2/preds'
L4 = ('ws3r', 'ws10r', 'ws15r', 'ws30r')


def js(name, d):
    r = json.load(open(os.path.join(PR, name + '.json')))
    idx = {str(s): i for i, s in enumerate(d['ts_utc'])}
    return [(idx[ts], kk) for ts, kk in r[d['k']]]


def jsens(tag, d):
    r = json.load(open(os.path.join(PR, 'sens', 'C41c_%s.json' % tag)))
    idx = {str(s): i for i, s in enumerate(d['ts_utc'])}
    return [(idx[ts], kk) for ts, kk in r[d['k']]]


NEW = {
    'NEW1': lambda d: sorted(set(N.NEW['NEW2'](d)) | set(js('C41c', d))),
    'NEW2': lambda d: sorted(set(js('C32', d)) | set(js('C41c', d))),
}
BASE = {
    'NEW1': lambda d: sum((h.allext(d, L) for L in L4), []) + js('B41', d),
    'NEW2': lambda d: js('B32', d) + js('B41', d),
}

if __name__ == '__main__':
    out = {}
    for cid in ('NEW1', 'NEW2'):
        print('==', cid)
        r = h2.score(NEW[cid], BASE[cid], show_days=True)
        out[cid] = {}
        for k in ('1min', '3min'):
            s, b, bl = r[k]
            x = S.score(cid, k, sorted(set(NEW[cid](S.dget(k)))))
            out[cid][k] = dict(C=x['C'], P=x['P'], ev=x['ev'], lead=x['lead'], wgaps=x['wgaps'], mean17=x['mean17'],
                               run17=x['run17'], base=bl['rate'], at_level=bl['at_level'], held=s['days_held'],
                               per_day=s['per_day'], base_day=bl['per_day_rate'], per_event=x['per_event'])
            print('   %s C/P %d/%d ev %d lead %s wgaps %d mean17 %s run17 %s base %s held %d/7' % (
                k, x['C'], x['P'], x['ev'], x['lead'], x['wgaps'], x['mean17'], x['run17'], bl['rate'], s['days_held']))
    # neighbours
    dd = {k: S.dget(k) for k in ('1min', '3min')}
    for k in dd:
        dd[k]['k'] = k
    tags = sorted(f[5:-5] for f in os.listdir(PR + '/sens') if f.startswith('C41c_') and f != 'C41c_base.json')
    NB = {'NEW1': [], 'NEW2': []}
    for t, kw in T.T1.items():
        if t == 'base':
            continue
        P = {k: sorted(set(T.c52(dd[k], **kw)) | set(js('C41c', dd[k]))) for k in dd}
        NB['NEW1'].append(T.row('T1 ' + t, T.sc(P)))
    for t in tags:
        P = {k: sorted(set(N.NEW['NEW2'](dd[k])) | set(jsens(t, dd[k]))) for k in dd}
        NB['NEW1'].append(T.row('T3 ' + t, T.sc(P)))
        P = {k: sorted(set(js('C32', dd[k])) | set(jsens(t, dd[k]))) for k in dd}
        NB['NEW2'].append(T.row('T3 ' + t, T.sc(P)))
    for cid, L in NB.items():
        h_ = sum(x['holds'] for x in L)
        allr = [dict(wg=(out[cid]['1min']['wgaps'], out[cid]['3min']['wgaps']),
                     m17lo=min(out[cid]['1min']['mean17'], out[cid]['3min']['mean17']),
                     evlo=min(out[cid]['1min']['ev'], out[cid]['3min']['ev']))] + \
               [dict(wg=x['wg'], m17lo=x['m17lo'], evlo=min(x['ev'])) for x in L]
        print('%s neighbours: holds on %d of %d (bar %d) | median events lower table %.0f | median wrong gaps %.1f | '
              'median mean17 lower table %.1f' % (cid, h_, len(L), int(np.ceil(len(L) * 2 / 3)),
                                                  np.median([a['evlo'] for a in allr]),
                                                  np.median([a['wg'][0] + a['wg'][1] for a in allr]),
                                                  np.median([a['m17lo'] for a in allr])))
        for x in L:
            if not x['holds']:
                print('    fails:', x['tag'], 'ev', x['ev'], 'wg', x['wg'], ', '.join(x['wg_ev']))
        out[cid]['neighbours'] = L
    json.dump(out, open(A1 + '/r2/new2.json', 'w'), indent=0)

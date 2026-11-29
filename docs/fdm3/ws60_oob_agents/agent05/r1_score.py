"""round 1 (agent05): score every candidate's predictions on one scorer, beside the event-order control at the same rows.

python3 r1_score.py [preds_dir]   (preds_dir holds C<n>.json from r1_extract.py)

Per table, for each candidate:
  P, C              predictions / correct (a prediction lasts until the next ws60r-to-oob, correct if it is that kind)
  ev                events predicted of 17 (at least one correct prediction points at it)
  lead              median over predicted events of (event ts - EARLIEST correct prediction's ts), min (the brief's lead)
  run_lead          median over events of (event ts - first row of the LAST unbroken run of correct predictions before
                    it), min; an event whose last prediction is wrong gets no run_lead
  gaps              gaps (event to event; window open to the first event) holding a prediction / gaps with every
                    prediction correct  -> the episode count (a bar count is not a sample size)
  ctl C/P           the event-order control AT THE SAME ROWS: the call is the opposite of the kind of the latest
                    ws60r-to-oob at or before the row; rows before the first event get no call
  off-order         rows where the candidate's call differs from that control (or the control has no call):
                    correct / rows, and the gaps they sit in. These are the only rows where the lines say something
                    the event order does not.
  lead/gap          median over predicted events of (lead / length of the gap the event closes)
"""
import glob
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05')
import h5n  # noqa: E402

PD = sys.argv[1] if len(sys.argv) > 1 else \
    '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/preds'


def gaps_of(d):
    ev, w0, ts = d['ev'], d['w0'], d['ts_ms']
    out = []
    for j, (i, kind) in enumerate(ev):
        start = w0 if j == 0 else ev[j - 1][0]
        out.append((start, i, (ts[i] - ts[start]) / 60000.0))
    return out


def alt_call(d, k):
    j = d['prv'][k]
    if j < 0:
        return None
    return 'under23' if d['ev'][j][1] == 'over77' else 'over77'


def score(d, P):
    ev, nxt, ts, w0 = d['ev'], d['nxt'], d['ts_ms'], d['w0']
    G = gaps_of(d)
    rows = sorted(set((int(k), kd) for k, kd in P if k >= w0 and nxt[int(k)] >= 0))
    per_gap = {}
    Cn = Ca = Pa = 0
    off = [0, 0]
    off_gaps = set()
    per_day = {}
    for k, kd in rows:
        j = nxt[k]
        ok = ev[j][1] == kd
        Cn += ok
        per_gap.setdefault(j, []).append((k, ok))
        a = alt_call(d, k)
        if a is not None:
            Pa += 1
            Ca += a == ev[j][1]
        if a != kd:
            off[1] += 1
            off[0] += ok
            off_gaps.add(j)
        dd = str(d['date'][k])
        per_day.setdefault(dd, [0, 0])
        per_day[dd][0] += ok
        per_day[dd][1] += 1
    lead, run_lead, frac = [], [], []
    run_ev = {}
    clean = first_ok = 0
    for j, L in per_gap.items():
        L.sort()
        oks = [o for _, o in L]
        clean += all(oks)
        first_ok += oks[0]
        cor = [k for k, o in L if o]
        if cor:
            le = (ts[ev[j][0]] - ts[cor[0]]) / 60000.0
            lead.append(le)
            frac.append(le / G[j][2] if G[j][2] > 0 else np.nan)
        if oks[-1]:
            i0 = len(oks) - 1
            while i0 > 0 and oks[i0 - 1]:
                i0 -= 1
            run_lead.append((ts[ev[j][0]] - ts[L[i0][0]]) / 60000.0)
            run_ev[int(j)] = run_lead[-1]
    md = lambda x: float(np.median(x)) if len(x) else -1.0
    lead17 = float(np.sum(lead)) / len(ev)
    per_ev = {int(j): round((ts[ev[j][0]] - ts[[k for k, o in sorted(L) if o][0]]) / 60000.0, 1)
              for j, L in per_gap.items() if any(o for _, o in L)}
    wrong_gaps = sorted(int(j) for j, L in per_gap.items() if not all(o for _, o in L))
    return {'run17': round(float(sum(run_ev.values())) / len(ev), 1), 'run_ev': run_ev, 'lead17': round(lead17, 1), 'per_ev': per_ev, 'wrong_gaps': wrong_gaps, 'P': len(rows), 'C': int(Cn), 'ev': len(lead), 'lead': md(lead), 'run_lead': md(run_lead),
            'gaps': len(per_gap), 'clean': clean, 'first_ok': first_ok, 'ctl': [int(Ca), Pa], 'off': off,
            'off_gaps': sorted(int(j) for j in off_gaps), 'frac': round(md(frac), 3), 'per_day': per_day}


def controls(d, which):
    """the three controls, as prediction lists on this table."""
    ev, w = d['ev'], d['ws60r']
    out = {}
    # K1: one call at each event row: the opposite kind (reads ws60r only)
    out['K1 event order, at each event row'] = [(i, 'under23' if kd == 'over77' else 'over77') for i, kd in ev]
    # K2: every row with ws60r < 23 -> over77, ws60r > 77 -> under23 (reads ws60r only)
    out['K2 ws60r beyond 23 / 77, every row'] = [(k, 'over77') for k in np.flatnonzero(w < 23)] + \
        [(k, 'under23') for k in np.flatnonzero(w > 77)]
    # K3: every ws3r close50 extremum, no condition
    import h5
    out['K3 every ws3r extremum, no condition'] = h5.to_preds(h5.extrema(d, 'ws3r'))
    return out


def main():
    res = {}
    for w in ('1min', '3min'):
        d = h5n.load(w)
        for p in sorted(glob.glob(os.path.join(PD, 'C*.json')), key=lambda s: int(os.path.basename(s)[1:-5])):
            cid = os.path.basename(p)[:-5]
            z = json.load(open(p))[w]
            assert z['ts0'] == int(d['ts_ms'][0]) and z['n'] == len(d['ts_ms']), (cid, w)
            res.setdefault(cid, {})[w] = score(d, z['P'])
        for name, P in controls(d, w).items():
            res.setdefault(name, {})[w] = score(d, [(int(k), kd) for k, kd in P])
    json.dump(res, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05/r1_score.json', 'w'), indent=0)
    hdr = '| id | table | C/P | ev | lead | run_lead | gaps clean | first ok | ctl C/P | off-order C/rows | off gaps | lead/gap |'
    print(hdr)
    print('|' + '---|' * 12)
    for cid, r in res.items():
        for w in ('1min', '3min'):
            s = r[w]
            print('| %s | %s | %d/%d | %d | %.1f | %.1f | %d/%d | %d/%d | %d/%d | %d/%d | %s | %.3f |' % (
                cid, w, s['C'], s['P'], s['ev'], s['lead'], s['run_lead'], s['clean'], s['gaps'], s['first_ok'],
                s['gaps'], s['ctl'][0], s['ctl'][1], s['off'][0], s['off'][1], ' '.join(map(str, s['off_gaps'])),
                s['frac']))


if __name__ == '__main__':
    main()

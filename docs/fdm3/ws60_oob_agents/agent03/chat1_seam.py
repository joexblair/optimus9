"""agent03 chat round 1, test S1 (bar set BEFORE the run, written here first):
QUESTION: agent01's seam-jump read (C1) was picked in-sample on 2 gaps (09-28 15:15 and 10-04 15:03 / 15:18, the wrongs
of C3). Every wrong of C11, C12, C13, C14, C46, C47, C48 sits in a DIFFERENT gap: the one before 2026-09-29 08:00:00
(an over77 after an over77), rows 09-28 22:28 .. 09-29 03:15. Does the same read clear that gap on rules it was not
picked on?
FILTER: a prediction made while 23 <= ws60r[T] <= 77 is kept only when ws60r's read at its latest 60-min seam agrees
with it (trough / over77: > 0; peak / under23: < 0). Predictions made while ws60r < 23 or > 77 are kept as they are.
  J = the jump: ws60r at the first row read after the hh:00 seam minus ws60r at the row before (C1's read, D.seam_in_row).
  I = his words "the 5-10 minutes after a seam show the true intent": ws60r at the last row read <= 10 min after the
      seam minus ws60r at the last row read <= 5 min after it; known at the first of those rows (1min: rows hh:09 - hh:04;
      3min: hh:09 - hh:03). Before it is known, the previous seam's value is used.
BAR (set before the run): the filter HOLDS on a candidate when, on BOTH tables, it leaves 0 wrong predictions, keeps
17/17 events, and the cover (sum of the earliest correct leads / sum of the 17 gaps) drops by 0.05 or less.
python3 chat1_seam.py CID ..."""
import json, sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
sys.path.insert(1, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D
import h3 as H
import chat1_score as S


def jump(d):
    s = np.flatnonzero(D.seam_in_row(d, 60)); s = s[s > 0]
    out = np.full(d['n'], np.nan); w = d['ws60r']
    for a, b in zip(s, list(s[1:]) + [d['n']]):
        out[a:b] = w[a] - w[a - 1]
    return out


def intent(d):
    s = np.flatnonzero(D.seam_in_row(d, 60)); w = d['ws60r']; ms = D.minutes_since_seam(d, 60)
    out = np.full(d['n'], np.nan); cur = np.nan; nxt_known = {}
    for a in s:
        r5 = [i for i in range(a, min(a + 12, d['n'])) if ms[i] <= 5.0 and (i == a or not D.seam_in_row(d, 60)[i])]
        r10 = [i for i in range(a, min(a + 12, d['n'])) if ms[i] <= 10.0 and (i == a or not D.seam_in_row(d, 60)[i])]
        if r5 and r10 and r10[-1] > r5[-1]:
            nxt_known[r10[-1]] = w[r10[-1]] - w[r5[-1]]
    for t in range(d['n']):
        if t in nxt_known:
            cur = nxt_known[t]
        out[t] = cur
    return out


def filt(d, preds, read):
    w = d['ws60r']; out = []
    for p, k in preds:
        if 23 <= w[p] <= 77:
            v = read[p]
            if np.isnan(v) or (k == 'over77' and not v > 0) or (k == 'under23' and not v < 0):
                continue
        out.append((p, k))
    return out


if __name__ == '__main__':
    res = {}
    for cid in sys.argv[1:]:
        P, _ = S.load_preds(cid)
        for k in ('1min', '3min'):
            d = H.get(k); pr = S.preds_rows(d, P[k])
            o = S.score(d, pr, S.trig_of(cid))
            for nm, rd in (('J', jump(d)), ('I', intent(d))):
                pf = filt(d, pr, rd); f = S.score(d, pf, S.trig_of(cid))
                holds = f['nwrong'] == 0 and f['ev'] == 17 and o['cover'] - f['cover'] <= 0.05
                res.setdefault(cid, {}).setdefault(nm, {})[k] = dict(C=f['C'], P=f['P'], ev=f['ev'], clean=f['clean'],
                    lead=f['lead'], cover=round(f['cover'], 3), cover0=round(o['cover'], 3), C0=o['C'], P0=o['P'],
                    ev0=o['ev'], lead0=o['lead'], holds=bool(holds), ord=f['order'], first=f['first'])
                print('%-4s %s %s  %d/%d ev%d lead%s cov %.2f  ->  %d/%d ev%d clean%d lead%s cov %.2f ord %d/%d  %s' % (
                    cid, k, nm, o['C'], o['P'], o['ev'], o['lead'], o['cover'], f['C'], f['P'], f['ev'], f['clean'],
                    f['lead'], f['cover'], f['order'][0], f['order'][1], 'HOLDS' if holds else 'fails'))
    json.dump(res, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03/chat1/seam_test.json', 'w'))

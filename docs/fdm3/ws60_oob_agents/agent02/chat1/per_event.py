"""chat round 1 (agent02): per-event lead (earliest correct prediction) of chosen candidates beside the gap from the
previous event (the most lead any prediction can have), plus the wrong predictions (row, kind, ws60r) of each.
Two no-line controls are scored with the same scorer:
  W-fence : every window row with ws60r < 23 -> over77, ws60r > 77 -> under23 (ws60r beyond the fence, no line)
  W-order : every window row after the first event -> the kind opposite to the last ws60r-to-oob at or before it
run: python3 per_event.py C11 C46 ..."""
import json
import sys

import numpy as np

import score_all as S

HERE = S.HERE


def controls(k):
    d = S.load(k)
    w, out_f, out_o = d['ws60r'], [], []
    evi, evk = d['evi'], d['evk']
    for T in np.flatnonzero(d['in_window']):
        ts = str(d['ts_utc'][T])
        if w[T] < 23:
            out_f.append([ts, 'over77'])
        elif w[T] > 77:
            out_f.append([ts, 'under23'])
        j = int(np.searchsorted(evi, T, side='right')) - 1
        if j >= 0:
            out_o.append([ts, 'over77' if evk[j] == 'under23' else 'under23'])
    return out_f, out_o


if __name__ == '__main__':
    ids = sys.argv[1:]
    preds = {c: json.load(open('%s/preds/%s.json' % (HERE, c))) for c in ids}
    for k in ('1min', '3min'):
        d = S.load(k)
        f, o = controls(k)
        preds.setdefault('W-fence', {})[k] = f
        preds.setdefault('W-order', {})[k] = o
    cols = ids + ['W-fence', 'W-order']
    for k in ('1min', '3min'):
        d = S.load(k)
        R = {c: S.score(k, preds[c][k]) for c in cols}
        print('\n%s per event: lead (min) of the earliest correct prediction; "-" = not predicted' % k)
        print('| # | event | kind | gap | ' + ' | '.join(cols) + ' |')
        print('|---|---|---|---|' + '---|' * len(cols))
        for j, e in enumerate(d['ev']):
            row = ['%s' % (R[c]['lead_by_event'][j] if R[c]['lead_by_event'][j] is not None else '-') for c in cols]
            print('| %d | %s | %s | %d | %s |' % (j, e['ts_utc'], e['kind'], d['gap'][j], ' | '.join(row)))
        print('| | sum (missed = 0) | | %d | %s |' % (sum(d['gap']), ' | '.join(
            '%d' % sum(v or 0 for v in R[c]['lead_by_event'].values()) for c in cols)))
        for c in ('W-fence', 'W-order'):
            x = R[c]
            print('%s %s: %d/%d = %.4f, events %d, median lead %s, stable %s, lead17 %s, gaps with wrong %d' % (
                c, k, x['C'], x['P'], x['prec'], x['ev'], x['lead'], x['stable'], x['lead17'], x['gap_wrong']))
        # wrong predictions per candidate
        for c in ids:
            wr = []
            for ts, kind in sorted(set(map(tuple, preds[c][k]))):
                T = d['row'][ts]
                if not d['in_window'][T]:
                    continue
                j = int(np.searchsorted(d['evi'], T, side='right'))
                if j < len(d['evi']) and d['evk'][j] != kind:
                    wr.append('%s %s ws60r %.1f -> ev#%d %s' % (ts, kind, d['ws60r'][T], j, d['ev'][j]['ts_utc']))
            print('  wrong %s %s (%d): %s' % (c, k, len(wr), '; '.join(wr[:12])))

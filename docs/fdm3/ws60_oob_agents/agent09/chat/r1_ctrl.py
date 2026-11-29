"""round 1 controls: rules with NO peak or trough of ws3r..ws30r, scored by h9.score.
CTRL-W: every row, ws60r[k] < 23 -> over77, ws60r[k] > 77 -> under23 (ws60r alone).
CTRL-E: every row, the kind opposite to the last ws60r-to-oob at or before k (event order alone).
CTRL-W3: CTRL-W read only at ws3r stretch extremum rows (any kind of extremum; the prediction is still the ws60r read)."""
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09')
import numpy as np, h9

def ctrl_w(d, rows=None):
    w = d['ws60r']; rows = range(len(w)) if rows is None else rows
    return [(k, 'over77') for k in rows if w[k] < 23] + [(k, 'under23') for k in rows if w[k] > 77]

def ctrl_e(d):
    ei = [e['i'] for e in d['ev']]; ek = [e['kind'] for e in d['ev']]
    out = []
    for k in range(len(d['ws60r'])):
        j = int(np.searchsorted(ei, k, side='right')) - 1
        if j >= 0:
            out.append((k, 'over77' if ek[j] == 'under23' else 'under23'))
    return out

def ws3_rows(d):
    return sorted({z['k'] for z in h9.both(h9.ext_stretch, d['ws3r'])})

if __name__ == '__main__':
    for nm, f in (('CTRL-W', ctrl_w), ('CTRL-E', ctrl_e), ('CTRL-W3', lambda d: ctrl_w(d, ws3_rows(d)))):
        for k in ('1min', '3min'):
            d = h9.load(k); r = h9.score(d, f(d))
            print(nm, k, '%d/%d=%.3f ev %d/%d lead %s' % (r['correct'], r['predictions'], r['correct'] / r['predictions'],
                  r['events_predicted'], r['events'], r['median_lead_min']),
                  'per_day', ' '.join('%s:%d/%d' % (dd[3:], *r['per_day'][dd]) for dd in h9.DAYS))
